// MCP tool server in JavaScript. Setup: npm install   Run (Langflow starts it for you): node server.js
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const PLAN = {
  surgery: "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
  therapy: "Physical therapy: 20 visits a year, after the deductible.",
};

const server = new McpServer({ name: "plan-rules", version: "1.0.0" });

server.registerTool(
  "get_plan_rule",
  {
    description: "Read a plan rule. Topics: surgery, therapy. Only looks.",
    inputSchema: { topic: z.string().describe("surgery or therapy") },
  },
  async ({ topic }) => {
    const rule = PLAN[topic.toLowerCase()] ?? "Not in the plan summary. Topics: surgery, therapy";
    return { content: [{ type: "text", text: rule }] };
  }
);

// Never use console.log here: stdout is the MCP channel. Use console.error for notes.
await server.connect(new StdioServerTransport());
