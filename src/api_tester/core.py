
import json, re, time, urllib.request, urllib.error

def substitute(value,env):
    if isinstance(value,str):
        return re.sub(r"\{\{(\w+)\}\}",lambda m:str(env.get(m.group(1),m.group(0))),value)
    if isinstance(value,dict): return {k:substitute(v,env) for k,v in value.items()}
    if isinstance(value,list): return [substitute(v,env) for v in value]
    return value

def json_path(data,path):
    cur=data
    for part in path.strip("$.").split(".") if path.strip("$.") else []:
        cur=cur[int(part)] if isinstance(cur,list) else cur[part]
    return cur

def check_assertions(resp,assertions):
    results=[]
    for a in assertions or []:
        kind=a.get("type"); ok=False; detail=""
        try:
            if kind=="status": ok=resp["status"]==a["equals"]; detail=f"status {resp['status']}"
            elif kind=="json": val=json_path(resp["json"],a["path"]); ok=val==a.get("equals"); detail=f"{a['path']}={val!r}"
            elif kind=="header": val=resp["headers"].get(a["name"].lower(),""); ok=a.get("contains","") in val; detail=f"{a['name']}: {val}"
            elif kind=="body_contains": ok=a["text"] in resp["body"]; detail="body contains check"
            elif kind=="max_ms": ok=resp["ms"]<=a["value"]; detail=f"{resp['ms']:.0f}ms"
            else: detail=f"unknown assertion {kind}"
        except Exception as e: detail=str(e)
        results.append({"type":kind,"ok":bool(ok),"detail":detail})
    return results

def run_request(req,env=None,timeout=30):
    req=substitute(req,env or {})
    data=None; headers=dict(req.get("headers") or {})
    if "json" in req: data=json.dumps(req["json"]).encode(); headers.setdefault("Content-Type","application/json")
    elif "body" in req: data=str(req["body"]).encode()
    r=urllib.request.Request(req["url"],data=data,headers=headers,method=req.get("method","GET").upper())
    start=time.time()
    try:
        with urllib.request.urlopen(r,timeout=timeout) as resp:
            body=resp.read().decode(errors="replace"); status=resp.status; hdrs={k.lower():v for k,v in resp.headers.items()}
    except urllib.error.HTTPError as e:
        body=e.read().decode(errors="replace"); status=e.code; hdrs={k.lower():v for k,v in e.headers.items()}
    ms=(time.time()-start)*1000
    try: parsed=json.loads(body)
    except Exception: parsed=None
    out={"name":req.get("name",req["url"]),"status":status,"ms":ms,"headers":hdrs,"body":body,"json":parsed}
    out["assertions"]=check_assertions(out,req.get("assertions"))
    out["ok"]=all(x["ok"] for x in out["assertions"]) if out["assertions"] else 200<=status<400
    return out

def run_collection(collection,env=None):
    merged={**(collection.get("env") or {}),**(env or {})}
    return [run_request(r,merged) for r in collection.get("requests",[])]
