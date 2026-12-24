import sys,os,json,glob; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from pacopilot.evals import score_case
cases=[json.load(open(p)) for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__),"..","evals","golden","GOLD-*.json")))]
res=[score_case(c) for c in cases]; print(json.dumps(res,indent=2))
print("mean field recall",round(sum(r["field_recall"] for r in res)/len(res),2),"n=",len(res))
