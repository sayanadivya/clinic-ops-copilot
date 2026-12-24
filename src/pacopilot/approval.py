def approve(result, reviewer, approved_at):
    if not reviewer or not approved_at: raise ValueError("named reviewer + timestamp required")
    if result["flags"]: raise ValueError(f"blocked by flags: {result['flags']}")
    if not result["checklist"]["complete"]: raise ValueError("packet incomplete")
    return {**result,"status":"approved","approval":{"reviewer":reviewer,"approved_at":approved_at}}
def export_packet(result):
    if result.get("status")!="approved": raise ValueError("human approval required before export")
    return {"packet":result["draft"],"checklist":result["checklist"],"approval":result["approval"]}
