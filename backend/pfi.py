freelancer_profiles: dict = {}

def update_pfi(freelancer_id: str, milestone_result: dict, deadline_met: bool) -> dict:
    profile = freelancer_profiles.get(freelancer_id, {
        "freelancer_id": freelancer_id,
        "total_milestones": 0,
        "completed": 0,
        "avg_quality_score": 0.0,
        "deadlines_met": 0,
        "pfi": 500,
        "grade": "C"
    })

    n = profile["total_milestones"] + 1
    profile["total_milestones"] = n
    score = milestone_result.get("score", 0)

    if milestone_result["status"] == "FULLY_COMPLETED":
        profile["completed"] += 1
    if deadline_met:
        profile["deadlines_met"] += 1

    profile["avg_quality_score"] = round(
        ((profile["avg_quality_score"] * (n - 1)) + score) / n, 2
    )

    completion_rate = profile["completed"] / n
    deadline_rate = profile["deadlines_met"] / n
    quality_norm = profile["avg_quality_score"] / 100

    pfi = round(300 + (quality_norm * 220) + (completion_rate * 200) + (deadline_rate * 130))
    profile["pfi"] = min(pfi, 850)

    if profile["pfi"] >= 780:
        profile["grade"] = "A+"
    elif profile["pfi"] >= 700:
        profile["grade"] = "A"
    elif profile["pfi"] >= 620:
        profile["grade"] = "B"
    elif profile["pfi"] >= 540:
        profile["grade"] = "C"
    else:
        profile["grade"] = "D"

    freelancer_profiles[freelancer_id] = profile
    return profile