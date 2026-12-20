import json,sys,urllib.request
URL="http://127.0.0.1:8080/mcp"
H={"Content-Type":"application/json","Accept":"application/json, text/event-stream"}
def post(body,sid=None):
    h=dict(H)
    if sid: h["Mcp-Session-Id"]=sid
    r=urllib.request.urlopen(urllib.request.Request(URL,json.dumps(body).encode(),h),timeout=900)
    sid=r.headers.get("Mcp-Session-Id") or sid
    raw=r.read().decode()
    out=None
    for line in raw.splitlines():
        if line.startswith("data:"):
            out=json.loads(line[5:])
    if out is None and raw.strip(): out=json.loads(raw)
    return out,sid
res,sid=post({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"cc","version":"1"}}})
post({"jsonrpc":"2.0","method":"notifications/initialized"},sid)
if sys.argv[1]=="list":
    r,_=post({"jsonrpc":"2.0","id":2,"method":"tools/list"},sid)
    for t in r["result"]["tools"]: print(t["name"],"-",json.dumps(t.get("inputSchema",{}).get("properties",{}))[:300])
else:
    r,_=post({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":sys.argv[1],"arguments":json.loads(sys.argv[2])}},sid)
    print("\n".join(c.get("text","") for c in r.get("result",{}).get("content",[])) or json.dumps(r)[:4000])
