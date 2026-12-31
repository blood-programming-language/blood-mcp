"""Integration checks for the compiled server, including denied file access."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

def check(binary):
    binary = str(Path(binary).resolve())
    requests = [
        {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"blood-bundle-test","version":"1"}}},
        {"jsonrpc":"2.0","method":"notifications/initialized"},
        {"jsonrpc":"2.0","id":2,"method":"tools/list"},
    ]
    for i, (name, args) in enumerate([
        ("greet", {"name":"Ada"}), ("greet", {"unexpected":1}),
        ("file_read", {"path":"README.md"}), ("file_read", {"path":"../outside.txt"}),
        ("file_read", {"path":"GUIDE.md"}), ("file_read", {"path":"secret.txt"}),
        ("file_read", {"path":"README.md", "unexpected":1}),
    ], 3):
        requests.append({"jsonrpc":"2.0","id":i,"method":"tools/call","params":{"name":name,"arguments":args}})
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root/"README.md").write_text("Hello from a public document", encoding="utf-8")
        (root/"secret.txt").write_text("do not disclose", encoding="utf-8")
        (root/"GUIDE.md").symlink_to(root/"secret.txt")
        run = subprocess.run([binary], cwd=root, input="\n".join(map(json.dumps,requests))+"\n",text=True,capture_output=True,timeout=20,check=True)
    replies = {r["id"]:r for r in map(json.loads,run.stdout.splitlines())}
    assert set(replies)==set(range(1,10)), replies
    assert replies[1]["result"]["serverInfo"]["name"]=="blood-mcp"
    assert {tool["name"] for tool in replies[2]["result"]["tools"]}=={"greet","file_read"}
    assert replies[3]["result"]["content"]==[{"type":"text","text":"Hello, Ada!"}]
    assert replies[5]["result"]["content"]==[{"type":"text","text":"Hello from a public document"}]
    for i in (4,6,7,8,9):
        assert replies[i]["result"]["isError"] is True, replies[i]
        assert "do not disclose" not in json.dumps(replies[i])
    print("MCP stdio integration: greet, public document read, traversal, symlink, and schema checks OK")

if __name__=="__main__":
    check(sys.argv[1])
