import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from pacopilot.pipeline import run_case
from pacopilot.approval import approve,export_packet
from pacopilot.audit import audit_entry
text=open(os.path.join(os.path.dirname(__file__),"..","examples","synthetic-denial.txt")).read()
r=run_case(text,["clinical_notes","order","eligibility_check","payer_policy_excerpt"])
print(json.dumps(r,indent=2))
try: export_packet(r)
except ValueError as e: print("export blocked:",e)
a=approve(r,"Divya (demo reviewer)","2026-12-24T00:00:00Z")
print(json.dumps(export_packet(a),indent=2))
print(json.dumps(audit_entry("approved",{"status":a["status"]},"2026-12-24T00:00:00Z"),indent=2))
