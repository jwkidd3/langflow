// Web API tool in plain Node.js (no packages). Run: node server.js
// Try: curl "http://localhost:8080/plan-rule?topic=surgery"
const http = require("http");

const PLAN = {
  surgery: "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
  therapy: "Physical therapy: 20 visits a year, after the deductible.",
};

http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost");
  if (url.pathname !== "/plan-rule") {
    res.writeHead(404, { "Content-Type": "application/json" });
    return res.end(JSON.stringify({ error: "Use /plan-rule?topic=surgery" }));
  }
  const topic = (url.searchParams.get("topic") || "").toLowerCase();
  const rule = PLAN[topic] || "Not in the plan summary. Topics: " + Object.keys(PLAN).join(", ");
  res.writeHead(200, { "Content-Type": "application/json" });
  res.end(JSON.stringify({ topic, rule }));
}).listen(process.env.PORT || 8080, () => console.log("Listening on http://localhost:" + (process.env.PORT || 8080)));
