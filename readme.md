<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=7c6aff&height=200&section=header&text=AI%20Payment%20Agent&fontSize=50&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Autonomous%20Escrow%20%C2%B7%20Quality%20Assurance%20%C2%B7%20Reputation%20Engine&descAlignY=55&descColor=c8c0ff" />

<br/>

[![Python](https://img.shields.io/badge/Python_3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Groq](https://img.shields.io/badge/Groq_LLaMA_3.3-FF6B35?style=for-the-badge&logo=meta&logoColor=white)](https://groq.com)
[![License](https://img.shields.io/badge/License-MIT-00e5a0?style=for-the-badge)](LICENSE)

<br/>

> **"What if no freelancer ever waited for payment again — and no employer ever paid for incomplete work?"**

<br/>

[🚀 Quick Start](#-quick-start) • [📖 API Docs](#-api-reference) • [🏗️ Architecture](#️-system-architecture) • [📊 PFI Score](#-professional-fidelity-index-pfi)

<br/>

</div>

---

## 🎯 The Problem We Solve
```
Traditional Freelance World:          With AI Payment Agent:
────────────────────────────          ──────────────────────
😤 Employer writes vague spec    →    ✅ AI decomposes into clear milestones
💸 Full payment upfront, risky   →    🔒 Funds locked in autonomous escrow
🕐 Weeks of waiting for payment  →    ⚡ Instant payout upon verified delivery
😤 Subjective work evaluation    →    🤖 Objective AI quality scoring (0-100)
❓ No freelancer accountability  →    📊 Merit-based PFI credit score
🔥 Disputes burn time & money    →    🔄 Automatic refund protocol
```

---

## ✨ What Makes This Different

This isn't another project management tool. This is a **fully autonomous AI agent** that acts as:

| Role | What it does |
|------|-------------|
| 🧠 **Project Manager** | Converts vague briefs into precise, time-bound technical milestones |
| 💰 **Financial Custodian** | Holds, releases, and refunds capital without human intervention |
| 🔍 **Quality Inspector** | Evaluates code, content & design submissions using LLMs |
| 📈 **Credit Bureau** | Maintains a dynamic, tamper-proof reputation score per freelancer |

---

## 🏗️ System Architecture
```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│   EMPLOYER                                    FREELANCER        │
│   ┌──────────┐   funds + spec                ┌──────────┐      │
│   │ emp_001  │ ──────────────────────────►   │ free_001 │      │
│   └──────────┘                               └──────────┘      │
│        │                                          │             │
│        ▼                                          ▼             │
│   ┌────────────────────────────────────────────────────────┐   │
│   │                  ⚡  AI AGENT CORE                     │   │
│   │                                                        │   │
│   │   ┌─────────────────┐      ┌─────────────────┐        │   │
│   │   │  🧩 NLP Engine  │      │  🔍 AQA Engine  │        │   │
│   │   │  Spec→Milestone │      │  Work → Score   │        │   │
│   │   │  LLaMA 3.3 70B  │      │  LLaMA 3.3 70B  │        │   │
│   │   └────────┬────────┘      └────────┬────────┘        │   │
│   │            │                        │                  │   │
│   │   ┌────────▼────────┐      ┌────────▼────────┐        │   │
│   │   │  🔒 Escrow Mgr  │      │  📊 PFI Engine  │        │   │
│   │   │  Lock→Release   │      │  Score → Grade  │        │   │
│   │   │  Auto Refund    │      │  300 to 850     │        │   │
│   │   └─────────────────┘      └─────────────────┘        │   │
│   │                                                        │   │
│   │   ┌──────────────────────────────────────────────┐    │   │
│   │   │          🔄 Dispute / Refund Engine          │    │   │
│   │   └──────────────────────────────────────────────┘    │   │
│   └────────────────────────────────────────────────────────┘   │
│                         │                                       │
│                         ▼                                       │
│                  📒 Immutable Transaction Ledger                │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🧩 Core Pillars

<details>
<summary><b>🔵 Pillar 1 — Intelligent Milestone Generator</b></summary>

<br/>

The agent ingests **any** project description and uses **LLaMA 3.3 70B** to produce a structured technical roadmap.

**Input:**
```
"Build me a website for my store"
```

**Output:** 4 milestones with:
- ✅ Specific deliverables checklist
- ✅ Time-bound deadlines
- ✅ Payment percentage (sums to 100%)
- ✅ Measurable evaluation criteria

</details>

<details>
<summary><b>🟢 Pillar 2 — Autonomous Escrow Engine</b></summary>

<br/>
```
Project Created
      │
      ▼
  💰 Total Budget Locked
      │
      ├──► Milestone 1 Complete → 20% Released → TXN-ID generated
      ├──► Milestone 2 Complete → 30% Released → TXN-ID generated
      ├──► Milestone 3 Complete → 25% Released → TXN-ID generated
      └──► Milestone 4 Complete → 25% Released → TXN-ID generated
                                        OR
                              ❌ Work Unmet → Full Refund to Employer
```

</details>

<details>
<summary><b>🟠 Pillar 3 — Automated Quality Assurance (AQA)</b></summary>

<br/>

| Verdict | Score Range | Financial Action |
|---------|-------------|-----------------|
| `FULLY_COMPLETED` | 85–100 | 100% of milestone payment released |
| `PARTIALLY_COMPLETED` | 40–84 | Pro-rated payment (score 70 → 70% released) |
| `UNMET` | 0–39 | Full refund protocol initiated |

Works for: **Code • Content • Design • Documentation**

</details>

<details>
<summary><b>🟡 Pillar 4 — Professional Fidelity Index (PFI)</b></summary>

<br/>
```
PFI = 300 + (Quality Score × 2.2) + (Completion Rate × 200) + (Deadline Rate × 130)
                    ▲                        ▲                        ▲
               40% weight               36% weight               24% weight
```

| Grade | Score | What It Unlocks |
|-------|-------|----------------|
| 🏆 A+ | 780–850 | Instant payments, premium project access |
| ⭐ A  | 700–779 | Priority matching, reduced escrow hold time |
| ✅ B  | 620–699 | Standard terms, reliable standing |
| ⚠️ C  | 540–619 | Closer monitoring, full escrow required |
| ❌ D  | 300–539 | Additional verification, restricted access |

</details>

---

## 📁 Project Structure
```
ai-payment-agent/
│
├── 📂 backend/
│   ├── 🐍 main.py        ← FastAPI server · 7 endpoints · CORS enabled
│   ├── 🤖 agent.py       ← NLP milestone generator · Groq LLaMA 3.3
│   ├── 🔍 aqa.py         ← AI quality evaluator · Groq LLaMA 3.3
│   ├── 💰 escrow.py      ← Payout & refund logic · transaction ledger
│   ├── 📊 pfi.py         ← Reputation score engine · grade calculator
│   └── 🔑 .env           ← API keys (gitignored!)
│
├── 📂 frontend/
│   └── 🌐 index.html     ← Live dashboard · dark theme · real-time stats
│
└── 📄 README.md
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Free Groq API key → [console.groq.com](https://console.groq.com)

### Installation
```bash
# 1. Clone
git clone https://github.com/yourusername/ai-payment-agent.git
cd ai-payment-agent

# 2. Install dependencies
pip install fastapi uvicorn groq python-dotenv pydantic

# 3. Add your Groq API key
echo "GROQ_API_KEY=gsk_your_key_here" > backend/.env

# 4. Run
cd backend
python -m uvicorn main:app --reload
```

### You're live! 🎉

| Interface | URL | Description |
|-----------|-----|-------------|
| 🎛️ Dashboard | `http://127.0.0.1:8000/ui` | Create projects, evaluate work, check PFI |
| 📖 Swagger | `http://127.0.0.1:8000/docs` | Interactive API documentation |
| 📊 Metrics | `http://127.0.0.1:8000/dashboard` | Live system stats |

---

## 🔌 API Reference

### `POST /project/create`
```json
{
  "description": "Build a React e-commerce website with cart, checkout and admin panel",
  "budget": 5000,
  "employer_id": "emp_001"
}
```

<details>
<summary>📥 See full response</summary>
```json
{
  "success": true,
  "project_id": "82B395B7",
  "project_title": "React E-commerce Website Development",
  "total_duration_days": 30,
  "milestones": [
    {
      "id": 1,
      "title": "Project Setup and Architecture",
      "description": "Initialize React app, configure tooling, set up folder structure",
      "deliverables": ["CRA initialized", "ESLint + Prettier configured", "Folder structure ready"],
      "deadline_days": 5,
      "payment_percentage": 20,
      "evaluation_criteria": ["Dev server runs without errors", "README with setup instructions"]
    }
  ],
  "escrow_created": true,
  "total_budget": 5000.0
}
```
</details>

---

### `POST /submission/evaluate`
```json
{
  "project_id": "82B395B7",
  "freelancer_id": "free_001",
  "milestone_id": 1,
  "work_type": "code",
  "submitted_work": "GitHub PR #12 — React project initialized. ESLint, Prettier, all criteria met.",
  "deadline_met": true
}
```

<details>
<summary>📥 See full response</summary>
```json
{
  "action": "PAYOUT_RELEASED",
  "evaluation": {
    "status": "FULLY_COMPLETED",
    "score": 92,
    "feedback": "All criteria met. Clean structure, proper tooling, well-documented.",
    "missing_items": [],
    "payment_recommendation": 92
  },
  "payment": {
    "payout_amount": 920.0,
    "remaining_locked": 4080.0,
    "transaction_id": "TXN-82B395B7-M1",
    "status": "SUCCESS"
  },
  "pfi": {
    "score": 714,
    "grade": "A",
    "total_milestones": 1
  }
}
```
</details>

---

### Other Endpoints
```http
GET  /project/{project_id}            → Full project + escrow status
GET  /freelancer/{freelancer_id}/pfi  → Reputation score + grade + history
GET  /dashboard                       → Live metrics
GET  /ui                              → Dashboard frontend
GET  /docs                            → Swagger UI
```

---

## 🛠️ Tech Stack

| Layer | Choice | Why |
|-------|--------|-----|
| **API** | FastAPI | Auto Swagger docs, async-ready, Pydantic validation |
| **AI** | Groq — LLaMA 3.3 70B | Free tier, blazing fast, structured JSON output |
| **Runtime** | Python 3.13 | Latest features, full type hint support |
| **Validation** | Pydantic v2 | Strict request/response schemas |
| **Frontend** | Vanilla HTML/CSS/JS | Zero dependencies, loads instantly |
| **Storage** | In-memory dict | Demo-ready — swap PostgreSQL for production |

---

## 🔮 Roadmap

- [x] NLP milestone generation
- [x] Autonomous escrow engine
- [x] AI quality assurance (AQA)
- [x] PFI reputation system (300–850)
- [x] REST API + Swagger UI
- [x] Live dashboard frontend
- [ ] Blockchain smart contracts for immutable escrow
- [ ] Stripe / Razorpay real payments
- [ ] PostgreSQL + Redis persistent storage
- [ ] JWT authentication for employers & freelancers
- [ ] GitHub repo auto-evaluation (scan actual code)
- [ ] Email / SMS milestone notifications
- [ ] Mobile app (React Native)

---

## ⚠️ Important Notes

> This is a **hackathon/demo project**. Storage is in-memory and resets on server restart. Not production-ready without a real database, authentication, and payment processor.

Never commit `.env` — add it to `.gitignore`:
```bash
echo ".env" >> .gitignore
echo "__pycache__/" >> .gitignore
```

---

## 📄 License

MIT License — free to use, modify, and build upon.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=7c6aff&height=120&section=footer&animation=fadeIn" />

**Built in 30 minutes · Powered by LLaMA 3.3 · Made with ⚡**

*If this sparked an idea — star it ⭐*

</div>