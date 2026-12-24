import re
URGENT=re.compile(r"(chest pain|bleeding|fever 10[3-9]|suicid|emergency|urgent)",re.I)
BILLING=re.compile(r"(bill|charge|insurance|claim|prior auth|denial)",re.I)
SCHED=re.compile(r"(appointment|reschedule|cancel|refill)",re.I)
def triage(text):
    flags=[]
    if URGENT.search(text): cat,prio="urgent_clinical","P0"
    elif BILLING.search(text): cat,prio="billing_priorauth","P2"
    elif SCHED.search(text): cat,prio="scheduling","P3"
    else: cat,prio="general","P3"
    draft=f"[DRAFT reply - human review] Thanks for contacting the clinic about: {text.strip()[:120]}"
    return {"category":cat,"priority":prio,"draft_reply":draft,"status":"draft","route_to":"nurse_queue" if prio=="P0" else "front_desk"}
