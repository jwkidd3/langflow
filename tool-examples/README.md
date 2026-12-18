# Tool examples: JavaScript, Go, Rust, Java, C#

Each language has two versions of the same tool, `get_plan_rule(topic)`. It looks up a plan rule for `surgery` or `therapy`. All data is fictional.

| Folder | What it is | How Langflow uses it |
|---|---|---|
| `<language>/api` | A tiny web API: `GET /plan-rule?topic=surgery` | **API Request** component, Tool Mode on |
| `<language>/mcp` | An MCP server over stdio | **MCP Tools** component |

## Status

| Language | api | mcp |
|---|---|---|
| JavaScript | tested | tested |
| Rust | tested | tested |
| Java | tested | tested |
| C# | tested | tested (see note) |
| Go | **not tested** (no Go on the machine they were written on) | **not tested** |

Tested means: built, started, and called with curl (api) or with a JSON-RPC client over stdio (mcp). None has been connected to a running Langflow or an AI model. Go needs `go mod tidy` before the first build and may need small fixes.

## What you need

| Language | Tools |
|---|---|
| JavaScript | Node.js 18 or newer |
| Go | Go 1.23 or newer |
| Rust | Rust (rustup), any recent stable |
| Java | api: JDK 11+. mcp: JDK 17+ and Maven |
| C# | .NET 8 SDK |

## Web API versions (all listen on port 8080; set `PORT` to change it)

| Language | Run (from the `api` folder) |
|---|---|
| JavaScript | `node server.js` |
| Go | `go run main.go` |
| Rust | `cargo run` |
| Java | `java PlanRuleApi.java` |
| C# | `dotnet run` |

Check it:

    curl "http://localhost:8080/plan-rule?topic=surgery"

Reply: `{"topic":"surgery","rule":"Knee surgery needs prior approval. Silver HDHP deductible is $3,200."}`

**In Langflow:** add **API Request**, switch **Tool Mode** on, set Method `GET` and URL `http://localhost:8080/plan-rule?topic={topic}`. Edit its action (sliders icon) to name it `get_plan_rule` with the description "Read a plan rule. Topics: surgery, therapy. Only looks." Connect it to the Agent's **Tools**. If Langflow runs in Docker, use `host.docker.internal` instead of `localhost`.

## MCP versions (Langflow starts them itself)

Build once, then give Langflow the command. Use full paths.

| Language | Build (from the `mcp` folder) | Command | Arguments |
|---|---|---|---|
| JavaScript | `npm install` | `node` | `/full/path/to/javascript/mcp/server.js` |
| Go | `go mod tidy` then `go build -o plan-rule-mcp` | `/full/path/to/go/mcp/plan-rule-mcp` | none |
| Rust | `cargo build --release` | `/full/path/to/rust/mcp/target/release/plan_rule_mcp` | none |
| Java | `mvn -q package` | `java` | `-jar /full/path/to/java/mcp/target/plan-rule-mcp.jar` |
| C# | `dotnet build -c Release` | `dotnet` | `/full/path/to/csharp/mcp/bin/Release/net8.0/PlanRuleMcp.dll` |

**In Langflow:** add **MCP Tools** ▸ **Add MCP Server** ▸ choose **STDIO** ▸ enter a name, the command, and the arguments ▸ Add. Pick `get_plan_rule` and connect the component to the Agent's **Tools**.

The Java command must use JDK 17 or newer. If `java` on your path is older, give the full path to a newer one.

Test any MCP server without Langflow:

    npx @modelcontextprotocol/inspector <command> <arguments>

## Notes

- **stdout is the channel.** An MCP stdio server must print nothing else to stdout (no `console.log`, `System.out`, `Console.WriteLine`). Log to stderr.
- **C#:** the package `ModelContextProtocol` is pinned to 2.3.1. The newest version at the time (2.5.0) crashed at start-up with the other packages; check before upgrading.
- **Same tool, five ways:** the data and the tool name are identical, so you can swap one language for another without changing the flow or the Agent's instructions.
