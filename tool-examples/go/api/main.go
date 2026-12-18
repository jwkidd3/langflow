// Web API tool in Go (standard library only). Run: go run main.go
// Try: curl "http://localhost:8080/plan-rule?topic=surgery"
package main

import (
	"encoding/json"
	"log"
	"net/http"
	"os"
	"strings"
)

var plan = map[string]string{
	"surgery": "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
	"therapy": "Physical therapy: 20 visits a year, after the deductible.",
}

func main() {
	http.HandleFunc("/plan-rule", func(w http.ResponseWriter, r *http.Request) {
		topic := strings.ToLower(r.URL.Query().Get("topic"))
		rule, ok := plan[topic]
		if !ok {
			rule = "Not in the plan summary. Topics: surgery, therapy"
		}
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]string{"topic": topic, "rule": rule})
	})
	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	log.Println("Listening on http://localhost:" + port)
	log.Fatal(http.ListenAndServe(":"+port, nil))
}
