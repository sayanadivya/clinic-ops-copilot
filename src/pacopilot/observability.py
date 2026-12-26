"""Structured logs, health, alerts. No PII in logs."""
import json, time
def log_event(event, **fields):
    rec={"ts":int(time.time()),"event":event,**fields}
    print(json.dumps(rec,sort_keys=True)); return rec
def health(checks):
    ok=all(checks.values()); return {"status":"ok" if ok else "degraded","checks":checks}
def alert_if(name,value,threshold):
    return {"alert":name,"firing":value>=threshold,"value":value,"threshold":threshold}
