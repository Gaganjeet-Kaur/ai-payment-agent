from datetime import datetime
from typing import Dict

escrows: Dict[str, dict] = {}

def create_escrow(project_id: str, total_amount: float, milestones: list) -> dict:
    escrow = {
        "project_id": project_id,
        "total_amount": total_amount,
        "locked_amount": total_amount,
        "released_amount": 0.0,
        "status": "ACTIVE",
        "milestone_payouts": {str(m["id"]): False for m in milestones},
        "transactions": [],
        "created_at": datetime.now().isoformat()
    }
    escrows[project_id] = escrow
    return escrow

def process_payout(project_id: str, milestone_id: int,
                   completion_pct: int, total_milestone_pct: int) -> dict:
    escrow = escrows.get(project_id)
    if not escrow:
        return {"error": "Escrow not found"}

    milestone_budget = escrow["total_amount"] * (total_milestone_pct / 100)
    payout = round(milestone_budget * (completion_pct / 100), 2)

    escrow["released_amount"] = round(escrow["released_amount"] + payout, 2)
    escrow["locked_amount"] = round(escrow["locked_amount"] - payout, 2)
    escrow["milestone_payouts"][str(milestone_id)] = True

    txn = {
        "txn_id": f"TXN-{project_id}-M{milestone_id}",
        "amount": payout,
        "type": "PAYOUT",
        "timestamp": datetime.now().isoformat()
    }
    escrow["transactions"].append(txn)

    return {
        "payout_amount": payout,
        "remaining_locked": escrow["locked_amount"],
        "transaction_id": txn["txn_id"],
        "status": "SUCCESS"
    }

def initiate_refund(project_id: str) -> dict:
    escrow = escrows.get(project_id)
    if not escrow:
        return {"error": "Escrow not found"}
    refund_amount = round(escrow["locked_amount"], 2)
    escrow["status"] = "REFUNDED"
    escrow["transactions"].append({
        "txn_id": f"REFUND-{project_id}",
        "amount": refund_amount,
        "type": "REFUND",
        "timestamp": datetime.now().isoformat()
    })
    escrow["locked_amount"] = 0.0
    return {"refund_amount": refund_amount, "status": "REFUNDED"}

def get_escrow(project_id: str) -> dict:
    return escrows.get(project_id, {"error": "Not found"})