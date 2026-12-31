# blood-mcp — MCP stdio examples with greet and allowlisted file_read

**MCP stdio examples with greet and allowlisted file_read.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental community project; Blood compiler 0.0.28. This v0.2.1 change is a review candidate until merged and CI passes.

## Verify

```sh
blood pkg fetch && blood check --frozen && blood test --frozen && blood lint --frozen && blood build --frozen -o blood_mcp && python3 test_stdio.py ./blood_mcp
```

Build the server, then register its absolute executable path in an MCP client using [mcp.example.json](mcp.example.json). `greet` accepts a string `name`; `file_read` accepts only `README.md` or `GUIDE.md` as `path`. Start the binary from a trusted project directory containing those public documents. The upstream MCP implementation handles framing.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | MCP stdio examples with greet and allowlisted file_read. |
| Where is the implementation? | [main.blood](main.blood). |
| Is this production-ready? | No. Not an OS sandbox. Reads only README.md and GUIDE.md from a trusted working directory; rejects symlinks and limits reads to 64 KiB. Hardlinks and a compromised working directory are outside its security boundary. |

## Reference

- [Extended usage guide](GUIDE.md)
- [Agent instructions](skills/blood-mcp/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.

## Related projects

- [Blood Programming Language community](https://github.com/blood-programming-language)
- [Documentation](https://blood-programming-language.github.io/libraries-blood-mcp.html)
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox)
- [blood-python](https://github.com/blood-programming-language/blood-python)

## Blood toolchain

Manifest: [package.blood](package.blood). Check with Blood 0.0.28: `blood check && blood test && blood lint`. The pinned shared CI also checks the build.
