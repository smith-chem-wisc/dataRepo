"""Call one tool of the datarepo MCP server: the kit for an outside reader (an agent given these tools and no source).
Set DATAREPO_EXE (a datarepo.exe) and DATAREPO_CATALOG (a scratch catalog, never aging's store when testing writes).
  python ask.py tools                         the tools, as an MCP client lists them
  python ask.py describe                      the catalog
  python ask.py describe <target> [detailed]  a table, view, enum or definition id; or 'tables'
  python ask.py search <query> [kind]
  python ask.py sql "<one read-only DuckDB statement>"
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
EXE = os.environ["DATAREPO_EXE"]
CATALOG = os.environ["DATAREPO_CATALOG"]
p = subprocess.Popen([EXE, "mcp", "--catalog", CATALOG], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding="utf-8")
n = 0


def call(method, params, notify=False):
    global n
    m = {"jsonrpc": "2.0", "method": method, "params": params}
    if not notify:
        n += 1
        m["id"] = n
    p.stdin.write(json.dumps(m) + chr(10))
    p.stdin.flush()
    while not notify:
        line = p.stdout.readline()
        if not line:
            sys.exit("the server stopped")
        j = json.loads(line)
        if j.get("id") == n:
            return j


call("initialize", {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "reader", "version": "0"}})
call("notifications/initialized", {}, True)
a = sys.argv[1:]
if a[0] == "tools":
    print(json.dumps([{k: t.get(k) for k in ("name", "description", "inputSchema")} for t in call("tools/list", {})["result"]["tools"]], indent=1))
else:
    args = {"describe": lambda: dict(zip(("target", "detail"), a[1:])), "search": lambda: dict(zip(("query", "kind"), a[1:])), "sql": lambda: {"query": a[1]}}[a[0]]()
    text = call("tools/call", {"name": "datarepo_" + a[0], "arguments": args})["result"]["content"][0]["text"]
    print(text)
    print(f"[{len(text)} characters]")
p.stdin.close()
p.wait(20)
