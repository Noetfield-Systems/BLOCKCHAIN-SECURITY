"""Evidence analysis, not a production service."""
import json,sys
from pathlib import Path
def evaluate(d):
    required=d["required"]
    if not required or len(set(required))!=len(required) or any(not isinstance(k,str) or not k for k in required): raise ValueError("unique required invariants")
    def index(rows):
        out={}
        for r in rows:
            k=r["id"]
            if k in out or r["status"] not in ("pass","fail","skipped") or not r["evidence"]: raise ValueError("invalid evidence")
            out[k]=r["status"]
        return out
    old=index(d["baseline"]); new=index(d["candidate"])
    if not d["baseline_revision"] or not d["candidate_revision"]: raise ValueError("revisions required")
    missing=[k for k in required if k not in new or new[k]=="skipped"]
    return {"missing":missing,"regressions":[k for k in required if old.get(k)=="pass" and new.get(k)=="fail"],"remediated":[k for k in required if old.get(k)=="fail" and new.get(k)=="pass"],"failed":[k for k in required if new.get(k)=="fail"],"coverage":(len(required)-len(missing))/len(required),"scope":"reported invariant evidence; no audit or independent execution"}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
