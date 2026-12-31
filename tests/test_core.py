
import json, sys, threading, unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0,"src")
from api_tester.core import json_path, run_collection, substitute
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body=json.dumps({"ok":True,"user":{"name":"Hi"}}).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(body)
    def log_message(self,*a): pass
class T(unittest.TestCase):
    def test_substitute(self): self.assertEqual(substitute("{{base}}/x",{"base":"https://e"}),"https://e/x")
    def test_json_path(self): self.assertEqual(json_path({"a":[{"b":2}]},"$.a.0.b"),2)
    def test_collection(self):
        srv=HTTPServer(("127.0.0.1",0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
        col={"env":{"base":f"http://127.0.0.1:{srv.server_port}"},"requests":[{"name":"health","url":"{{base}}/","assertions":[{"type":"status","equals":200},{"type":"json","path":"$.user.name","equals":"Hi"}]}]}
        res=run_collection(col); srv.shutdown(); self.assertTrue(res[0]["ok"])
if __name__=="__main__": unittest.main()
