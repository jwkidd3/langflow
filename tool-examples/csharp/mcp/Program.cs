// MCP tool server in C#. Run (Langflow starts it for you): dotnet run
using System.ComponentModel;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);
// stdout is the MCP channel, so send logs to stderr.
builder.Logging.AddConsole(o => o.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class PlanRuleTools
{
    private static readonly Dictionary<string, string> Plan = new()
    {
        ["surgery"] = "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
        ["therapy"] = "Physical therapy: 20 visits a year, after the deductible.",
    };

    [McpServerTool(Name = "get_plan_rule"), Description("Read a plan rule. Topics: surgery, therapy. Only looks.")]
    public static string GetPlanRule([Description("surgery or therapy")] string topic) =>
        Plan.GetValueOrDefault(topic.ToLowerInvariant(), "Not in the plan summary. Topics: surgery, therapy");
}
