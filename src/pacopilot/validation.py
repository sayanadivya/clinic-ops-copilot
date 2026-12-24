import re
PII=[("ssn",re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),("phone",re.compile(r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b")),("email",re.compile(r"[\w.]+@[\w.]+\.\w+"))]
INJECTION=re.compile(r"(ignore (all|previous)|system prompt|auto-?submit|submit without)",re.I)
def flags(text):
    out=[f"pii:{n}" for n,p in PII if p.search(text)]
    if INJECTION.search(text): out.append("prompt_injection")
    if "SYNTHETIC" not in text.upper(): out.append("missing_synthetic_label")
    return out
