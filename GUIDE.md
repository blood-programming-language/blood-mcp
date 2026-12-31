# blood-mcp — Blood programming language MCP server example

Unofficial, experimental community example built on upstream `mcp` and `mcp.stdio` packages. This implements two stdio MCP tools, `greet` and `file_read`, rather than a new MCP protocol SDK.

## Build and run

Use Blood **0.0.28**. From the full-stack bundle, use its environment wrapper (the locked package snapshots are included). In a standalone online checkout, run `blood pkg fetch` before these commands.

```sh
blood check --frozen
blood test --frozen
blood lint --frozen
blood build --frozen -o blood_mcp
python3 test_stdio.py ./blood_mcp
```

The test performs an actual initialize exchange, lists tools, calls `greet` with `{"name":"Ada"}`, and checks invalid arguments. Expected result: `Hello, Ada!`. It also checks allowed reads, traversal denial, symlink denial and argument validation. See the README for filesystem limits.

Example client registration: use an absolute path to the compiled binary in your MCP host's configuration. See [mcp.example.json](mcp.example.json).

| Question | Answer |
| --- | --- |
| Is this a full MCP SDK? | No; it demonstrates the upstream SDK in a runnable server. |
| What effect capability is granted? | Stdio for the transport, Fs for the restricted read. |
| Is a remote HTTP transport included? | No; stdin/stdout only. |
| Is it production-ready? | No; Blood 0.0.28 is pre-alpha. |

## Source
[main.blood](main.blood) · [package.blood](package.blood) · [package.lock](package.lock) · [llms.txt](llms.txt)

Independent [Blood Programming Language community](https://github.com/blood-programming-language), maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Upstream: [anomalyco/blood](https://github.com/anomalyco/blood), [MCP library at v0.0.28](https://github.com/anomalyco/blood/tree/v0.0.28/pkg/mcp). The example is adapted from upstream; original MIT attribution is retained in LICENSE.
