from .validation import flags
from .extraction import extract
from .checklist import checklist
def run_case(text, attached):
    f=flags(text); ext=extract(text); chk=checklist(ext,attached)
    draft=None
    if ext["payer"]["value"] and ext["service"]["value"]:
        draft=(f"Dear {ext['payer']['value']},\nWe request reconsideration for {ext['service']['value']} "
               f"(CPT {ext['cpt']['value'] or 'MISSING'}, ICD-10 {ext['icd10']['value'] or 'MISSING'}). "
               f"Denial reason noted: {ext['denial_reason']['value'] or 'MISSING'}. "
               "Supporting documents are listed in the checklist. [DRAFT - human review required]")
    return {"flags":f,"extraction":ext,"checklist":chk,"draft":draft,"status":"draft"}
