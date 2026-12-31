"""End-to-end stdio smoke test against a real compiled binary."""
import json
from pathlib import Path
import subprocess
import sys

def check(binary):
    requests = [
        {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"blood-bundle-test","version":"1"}}},
        {"jsonrpc":"2.0","method":"notifications/initialized"},
        {"jsonrpc":"2.0","id":2,"method":"tools/list"},
        {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"greet","arguments":{"name":"Ada"}}},
        {"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"greet","arguments":{"unexpected":1}}},
    ]
    run = subprocess.run([str(Path(binary).resolve())],input="\n".join(map(json.dumps,requests))+"\n",text=True,capture_output=True,timeout=20,check=True)
    replies = {r["id"]:r for r in map(json.loads,run.stdout.splitlines())}
    assert set(replies)=={1,2,3,4}, replies
    assert replies[1]["result"]["serverInfo"]["name"]=="blood-mcp", replies[1]
    assert [tool["name"] for tool in replies[2]["result"]["tools"]]==["greet"], replies[2]
    assert replies[3]["result"]["content"]==[{"type":"text","text":"Hello, Ada!"}], replies[3]
    assert replies[4]["result"]["isError"] is True, replies[4]
    print("MCP stdio integration: handshake, tools/list, greet and bad arguments OK")
if __name__=="__main__":
    check(sys.argv[1])
