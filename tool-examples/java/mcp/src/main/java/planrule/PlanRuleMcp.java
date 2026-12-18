// MCP tool server in Java (needs JDK 17 or newer).
// Build: mvn -q package      Run (Langflow starts it for you): java -jar target/plan-rule-mcp.jar
package planrule;

import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpServerFeatures;
import io.modelcontextprotocol.server.transport.StdioServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema;
import java.util.Map;

public class PlanRuleMcp {
    static final Map<String, String> PLAN = Map.of(
        "surgery", "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
        "therapy", "Physical therapy: 20 visits a year, after the deductible.");

    public static void main(String[] args) throws Exception {
        var mapper = McpJsonDefaults.getMapper();

        var tool = McpSchema.Tool.builder()
            .name("get_plan_rule")
            .description("Read a plan rule. Topics: surgery, therapy. Only looks.")
            .inputSchema(mapper, """
                {"type":"object",
                 "properties":{"topic":{"type":"string","description":"surgery or therapy"}},
                 "required":["topic"]}""")
            .build();

        var spec = McpServerFeatures.SyncToolSpecification.builder()
            .tool(tool)
            .callHandler((exchange, request) -> {
                String topic = String.valueOf(request.arguments().getOrDefault("topic", "")).toLowerCase();
                String rule = PLAN.getOrDefault(topic, "Not in the plan summary. Topics: surgery, therapy");
                return McpSchema.CallToolResult.builder().addTextContent(rule).build();
            })
            .build();

        // stdout is the MCP channel: never print to System.out.
        McpServer.sync(new StdioServerTransportProvider(mapper))
            .serverInfo("plan-rules", "1.0.0")
            .capabilities(McpSchema.ServerCapabilities.builder().tools(true).build())
            .tools(spec)
            .build();
        Thread.currentThread().join();   // keep running until Langflow stops us
    }
}
