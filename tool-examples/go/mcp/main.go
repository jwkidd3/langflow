// MCP tool server in Go. Setup: go mod tidy   Build: go build -o plan-rule-mcp
// Run (Langflow starts it for you): ./plan-rule-mcp
package main

import (
	"context"
	"log"
	"strings"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

var plan = map[string]string{
	"surgery": "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
	"therapy": "Physical therapy: 20 visits a year, after the deductible.",
}

type Input struct {
	Topic string `json:"topic" jsonschema:"surgery or therapy"`
}

type Output struct {
	Rule string `json:"rule" jsonschema:"the plan rule"`
}

func GetPlanRule(ctx context.Context, req *mcp.CallToolRequest, in Input) (*mcp.CallToolResult, Output, error) {
	rule, ok := plan[strings.ToLower(in.Topic)]
	if !ok {
		rule = "Not in the plan summary. Topics: surgery, therapy"
	}
	return nil, Output{Rule: rule}, nil
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "plan-rules", Version: "v1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "get_plan_rule", Description: "Read a plan rule. Topics: surgery, therapy. Only looks."}, GetPlanRule)
	// stdout is the MCP channel: log to stderr only (the log package already does).
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
