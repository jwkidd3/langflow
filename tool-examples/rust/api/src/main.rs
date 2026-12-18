// Web API tool in Rust (standard library only). Run: cargo run
// Try: curl "http://localhost:8080/plan-rule?topic=surgery"
use std::io::{BufRead, BufReader, Write};
use std::net::{TcpListener, TcpStream};

fn rule_for(topic: &str) -> &'static str {
    match topic {
        "surgery" => "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
        "therapy" => "Physical therapy: 20 visits a year, after the deductible.",
        _ => "Not in the plan summary. Topics: surgery, therapy",
    }
}

fn handle(mut stream: TcpStream) {
    let mut request_line = String::new();
    if BufReader::new(&stream).read_line(&mut request_line).is_err() {
        return;
    }
    // e.g. "GET /plan-rule?topic=surgery HTTP/1.1"
    let target = request_line.split_whitespace().nth(1).unwrap_or("/");
    let (path, query) = target.split_once('?').unwrap_or((target, ""));
    let (status, body) = if path == "/plan-rule" {
        let topic = query
            .split('&')
            .find_map(|pair| pair.strip_prefix("topic="))
            .unwrap_or("")
            .to_lowercase();
        let rule = rule_for(&topic);
        ("200 OK", format!("{{\"topic\":\"{}\",\"rule\":\"{}\"}}", topic.replace('"', ""), rule))
    } else {
        ("404 Not Found", "{\"error\":\"Use /plan-rule?topic=surgery\"}".to_string())
    };
    let reply = format!(
        "HTTP/1.1 {}\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{}",
        status,
        body.len(),
        body
    );
    let _ = stream.write_all(reply.as_bytes());
}

fn main() {
    let port = std::env::var("PORT").unwrap_or_else(|_| "8080".into());
    let listener = TcpListener::bind(format!("127.0.0.1:{port}")).expect("port in use?");
    println!("Listening on http://localhost:{port}");
    for stream in listener.incoming().flatten() {
        handle(stream);
    }
}
