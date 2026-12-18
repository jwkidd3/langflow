# Agent X-ray

Shows what an agent really does: what is sent to the model, what comes back, and the tools your own code runs. All data is fictional. You need an OpenRouter API key.

There are two versions with the same behaviour.

## A. Terminal script (`agent-xray.py`)

1. Open Terminal.
2. Set your key:

       export OPENROUTER_API_KEY=your-key

3. Run it:

       python3 /Users/jwkidd3/Downloads/PP06-Instructor/solutions/demos/agent-xray.py

4. Press Enter to step through each call.

Add `--raw` to see the full JSON. Type `forget` to clear memory, `quit` to exit.

## B. Langflow (`agent-xray-flow.json`)

1. Start Langflow and open your project.
2. Drag `agent-xray-flow.json` onto the project page.
3. Open the **Agent X-ray** flow.
4. On the **Agent X-ray** box, enter your key in **OpenRouter API Key**.
5. Click **Playground** and ask your question. The trace appears as the reply.

Turn on **Show Raw JSON** for the full requests and replies. Start a new chat to clear memory.

If the upload fails: create a blank flow, add **New Custom Component**, paste in `agent_xray_component.py`, save, and connect **Chat Input → Agent X-ray → Chat Output**.

## Demo questions

1. `What should case-2207 check before surgery?` (watch the tool calls)
2. `And therapy afterwards?` (watch the earlier question and answer being sent again)
3. Start fresh, then ask `And therapy afterwards?` (the model no longer knows the case)

## What to point out

- The model remembers nothing. Memory is earlier messages sent again.
- The model never runs a tool. It asks; our code runs it.
- One question can mean several model calls, so more tokens.
