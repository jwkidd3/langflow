// MCP tool server in Rust. Build: cargo build --release
// Run (Langflow starts it for you): cargo run --release
use rmcp::{handler::server::wrapper::Parameters, schemars, tool, tool_router, transport::stdio, ServiceExt};

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
struct PlanRuleParams {
    /// surgery or therapy
    topic: String,
}

#[derive(Clone)]
struct PlanRules;

#[tool_router(server_handler)]
impl PlanRules {
    #[tool(description = "Read a plan rule. Topics: surgery, therapy. Only looks.")]
    fn get_plan_rule(&self, Parameters(PlanRuleParams { topic }): Parameters<PlanRuleParams>) -> String {
        match topic.to_lowercase().as_str() {
            "surgery" => "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.".into(),
            "therapy" => "Physical therapy: 20 visits a year, after the deductible.".into(),
            _ => "Not in the plan summary. Topics: surgery, therapy".into(),
        }
    }
}

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    // stdout is the MCP channel: print notes to stderr only.
    let service = PlanRules.serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
