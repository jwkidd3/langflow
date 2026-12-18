// Web API tool in Java (JDK only, 11 or newer). Run: java PlanRuleApi.java
// Try: curl "http://localhost:8080/plan-rule?topic=surgery"
import com.sun.net.httpserver.HttpServer;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.Map;

public class PlanRuleApi {
    static final Map<String, String> PLAN = Map.of(
        "surgery", "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
        "therapy", "Physical therapy: 20 visits a year, after the deductible.");

    static String query(String raw, String key) {
        if (raw == null) return "";
        for (String pair : raw.split("&")) {
            if (pair.startsWith(key + "=")) return pair.substring(key.length() + 1).toLowerCase();
        }
        return "";
    }

    public static void main(String[] args) throws Exception {
        int port = Integer.parseInt(System.getenv().getOrDefault("PORT", "8080"));
        HttpServer server = HttpServer.create(new InetSocketAddress(port), 0);
        server.createContext("/plan-rule", exchange -> {
            String topic = query(exchange.getRequestURI().getRawQuery(), "topic");
            String rule = PLAN.getOrDefault(topic, "Not in the plan summary. Topics: surgery, therapy");
            String json = "{\"topic\":\"" + topic.replace("\"", "") + "\",\"rule\":\"" + rule + "\"}";
            byte[] bytes = json.getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().add("Content-Type", "application/json");
            exchange.sendResponseHeaders(200, bytes.length);
            try (OutputStream out = exchange.getResponseBody()) { out.write(bytes); }
        });
        server.start();
        System.out.println("Listening on http://localhost:" + port);
    }
}
