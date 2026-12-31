# blood-mcp — MCP stdio greet example using upstream Blood MCP

**MCP stdio greet example using upstream Blood MCP.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental local v0.2.0 upgrade candidate. Blood-native code targets compiler 0.0.28. GitHub publication and remote CI are separate gates.

## Verify

```sh
blood check && blood test && blood lint && blood build -o blood_mcp && python3 test_stdio.py ./blood_mcp
```

Build the server, then register its absolute executable path in an MCP client using [mcp.example.json](mcp.example.json). The greet tool takes an object with a string `name`; the upstream MCP protocol implementation handles framing.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | MCP stdio greet example using upstream Blood MCP. |
| Where is the implementation? | [main.blood](main.blood). |
| Is this production-ready? | No. One greeting tool; not a replacement for upstream MCP or a production service. |

## Reference

- [Extended usage guide](GUIDE.md)
- [Agent instructions](skills/blood-mcp/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.
