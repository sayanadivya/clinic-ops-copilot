REQUIRED_DOCS=["clinical_notes","order","eligibility_check","payer_policy_excerpt"]
def checklist(extraction, attached):
    missing_fields=[k for k,v in extraction.items() if not v["value"]]
    missing_docs=[d for d in REQUIRED_DOCS if d not in attached]
    return {"missing_fields":missing_fields,"missing_docs":missing_docs,
            "complete":not missing_fields and not missing_docs,
            "score":round(100*(1-(len(missing_fields)+len(missing_docs))/(len(extraction)+len(REQUIRED_DOCS))))}
