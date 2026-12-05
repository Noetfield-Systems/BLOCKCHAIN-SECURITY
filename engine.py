"""Bounded specialist reference instrument. Local explicit inputs only."""
import json
import sys
from pathlib import Path

def analyze(data):
    balances=dict(data["initial"])
    if any(type(v) is not int or v<0 for v in balances.values()): raise ValueError("nonnegative integer balances required")
    supply=sum(balances.values()); seen=set(); findings=[]
    for event in data["events"]:
        i=event["id"]; a=event["sender"]; b=event["receiver"]; n=event["amount"]
        if not isinstance(i,str) or not i or type(n) is not int or n<=0 or a==b: raise ValueError("invalid event")
        if i in seen:
            findings.append({"event":i,"violation":"duplicate_event"}); continue
        seen.add(i)
        if balances.get(a,0)<n:
            findings.append({"event":i,"violation":"insufficient_balance"}); continue
        balances[a]-=n; balances[b]=balances.get(b,0)+n
    return {"balances":balances,"conserved":sum(balances.values())==supply,"findings":findings,"scope":"supplied transfer trace only; not smart contract audit"}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    result=analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps(result,indent=2,sort_keys=True))
