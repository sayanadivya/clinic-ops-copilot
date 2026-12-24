import hashlib, json
def audit_entry(event, payload, ts):
    body=json.dumps(payload,sort_keys=True)
    return {"event":event,"ts":ts,"sha256":hashlib.sha256(body.encode()).hexdigest(),"payload":payload}
