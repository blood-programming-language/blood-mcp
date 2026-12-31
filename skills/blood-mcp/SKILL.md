---
name: blood-mcp
description: "MCP stdio greet example using upstream Blood MCP — inspect, test and integrate within stated limits."
---

# blood-mcp

Read the root README and SECURITY before integration.

```sh
blood check && blood test && blood lint && blood build -o blood_mcp && python3 test_stdio.py ./blood_mcp
```

Scope: One greeting tool; not a replacement for upstream MCP or a production service.
