from .pipeline import run_case
def score_case(case):
    r=run_case(case["text"],case.get("attached",[]))
    exp=case["expected"]; hits=sum(1 for k,v in exp.items() if r["extraction"].get(k,{}).get("value")==v)
    return {"id":case["id"],"field_recall":round(hits/max(len(exp),1),2),
            "complete_match":r["checklist"]["complete"]==case.get("expected_complete",False),
            "flags":r["flags"]}
