import re
FIELDS={"payer":r"Payer:\s*(.+)","service":r"Service:\s*(.+)","cpt":r"CPT:\s*([0-9]{5})","icd10":r"ICD-10:\s*([A-Z][0-9]{2}(?:\.[0-9A-Z]+)?)","denial_reason":r"Denial reason:\s*(.+)","deadline":r"Appeal deadline:\s*(\d{4}-\d{2}-\d{2})","member_id":r"Member ID:\s*(SYN-[0-9]+)"}
def extract(text):
    lines=text.splitlines(); out={}
    for name,pat in FIELDS.items():
        out[name]={"value":None,"citation":None}
        for i,line in enumerate(lines,1):
            m=re.search(pat,line)
            if m: out[name]={"value":m.group(1).strip(),"citation":f"line {i}: {line.strip()}"}; break
    return out
