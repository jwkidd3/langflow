// Web API tool in C# (.NET 8 minimal API). Run: dotnet run
// Try: curl "http://localhost:8080/plan-rule?topic=surgery"
var plan = new Dictionary<string, string>
{
    ["surgery"] = "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
    ["therapy"] = "Physical therapy: 20 visits a year, after the deductible.",
};

var app = WebApplication.CreateBuilder(args).Build();
app.MapGet("/plan-rule", (string? topic) =>
{
    var key = (topic ?? "").ToLowerInvariant();
    var rule = plan.GetValueOrDefault(key, "Not in the plan summary. Topics: surgery, therapy");
    return Results.Json(new { topic = key, rule });
});
app.Run("http://localhost:" + (Environment.GetEnvironmentVariable("PORT") ?? "8080"));
