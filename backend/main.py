from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import generate_milestones
from aqa import evaluate_submission
from escrow import create_escrow, process_payout, initiate_refund, get_escrow, escrows
from pfi import update_pfi, freelancer_profiles
import uuid

app = FastAPI(
    title="AI Autonomous Payment Agent",
    description="Intelligent escrow, AQA, and reputation system for freelancers",
    version="1.0.0"
)

@app.get("/ui")
def dashboard_ui():
    return FileResponse("dashboard.html")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

projects = {}

class ProjectRequest(BaseModel):
    description: str
    budget: float
    employer_id: str

class SubmissionRequest(BaseModel):
    project_id: str
    freelancer_id: str
    milestone_id: int
    work_type: str
    submitted_work: str
    deadline_met: bool = True

@app.get("/")
def root():
    return {
        "message": "AI Payment Agent is running!",
        "docs": "Visit /docs for Swagger UI",
        "endpoints": ["/project/create", "/submission/evaluate",
                      "/project/{id}", "/freelancer/{id}/pfi"]
    }

@app.post("/project/create")
def create_project(req: ProjectRequest):
    try:
        project_id = str(uuid.uuid4())[:8].upper()
        milestones_data = generate_milestones(req.description, req.budget)
        escrow = create_escrow(project_id, req.budget, milestones_data["milestones"])
        projects[project_id] = {
            "employer_id": req.employer_id,
            "data": milestones_data,
            "escrow": escrow
        }
        return {
            "success": True,
            "project_id": project_id,
            "project_title": milestones_data["project_title"],
            "total_duration_days": milestones_data["total_duration_days"],
            "milestones": milestones_data["milestones"],
            "escrow_created": True,
            "total_budget": req.budget
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/submission/evaluate")
def evaluate(req: SubmissionRequest):
    project = projects.get(req.project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    milestone = next(
        (m for m in project["data"]["milestones"] if m["id"] == req.milestone_id),
        None
    )
    if not milestone:
        raise HTTPException(status_code=404, detail="Milestone not found")

    result = evaluate_submission(milestone, req.submitted_work, req.work_type)

    if result["status"] == "UNMET":
        payment = initiate_refund(req.project_id)
        action = "REFUND_INITIATED"
    else:
        payment = process_payout(
            req.project_id,
            req.milestone_id,
            result["payment_recommendation"],
            milestone["payment_percentage"]
        )
        action = "PAYOUT_RELEASED"

    pfi = update_pfi(req.freelancer_id, result, req.deadline_met)

    return {
        "action": action,
        "evaluation": result,
        "payment": payment,
        "pfi": {
            "score": pfi["pfi"],
            "grade": pfi["grade"],
            "total_milestones": pfi["total_milestones"]
        }
    }

@app.get("/project/{project_id}")
def get_project(project_id: str):
    p = projects.get(project_id.upper())
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
    escrow = get_escrow(project_id.upper())
    return {**p["data"], "escrow": escrow}

@app.get("/freelancer/{freelancer_id}/pfi")
def get_freelancer_pfi(freelancer_id: str):
    profile = freelancer_profiles.get(freelancer_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Freelancer not found")
    return profile

@app.get("/dashboard")
def dashboard():
    return {
        "total_projects": len(projects),
        "total_freelancers": len(freelancer_profiles),
        "active_escrows": sum(1 for e in escrows.values() if e["status"] == "ACTIVE"),
        "total_locked": sum(e["locked_amount"] for e in escrows.values()),
        "total_released": sum(e["released_amount"] for e in escrows.values())
    }