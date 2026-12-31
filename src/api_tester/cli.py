
import argparse, json, sys
from .core import run_collection, run_request
def main(argv=None):
    ap=argparse.ArgumentParser(prog="api-tester-cli",description="API tester: collections, environments and assertions from the CLI")
    ap.add_argument("collection",nargs="?",help="Collection JSON file")
    ap.add_argument("--url",help="Single request URL instead of a collection")
    ap.add_argument("--method",default="GET")
    ap.add_argument("--env",action="append",default=[],help="KEY=VALUE (repeatable)")
    ap.add_argument("--json",action="store_true",help="JSON report")
    a=ap.parse_args(argv)
    env=dict(x.split("=",1) for x in a.env)
    if a.url: results=[run_request({"url":a.url,"method":a.method},env)]
    elif a.collection: results=run_collection(json.load(open(a.collection)),env)
    else: ap.error("give a collection file or --url")
    if a.json: print(json.dumps(results,indent=2,default=str))
    else:
        for r in results:
            print(f"{'PASS' if r['ok'] else 'FAIL'} {r['name']} -> {r['status']} ({r['ms']:.0f}ms)")
            for x in r["assertions"]: print(f"  {'✓' if x['ok'] else '✗'} {x['type']}: {x['detail']}")
        print(f"\n{sum(r['ok'] for r in results)}/{len(results)} passed")
    return 0 if all(r["ok"] for r in results) else 1
if __name__=="__main__": raise SystemExit(main())
