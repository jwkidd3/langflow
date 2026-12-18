import asyncio
import json
import urllib.error
import urllib.request
import uuid

from lfx.custom.custom_component.component import Component
from lfx.io import BoolInput, IntInput, MessageTextInput, Output, SecretStrInput, StrInput
from lfx.memory import aget_messages
from lfx.schema.message import Message

URL = "https://openrouter.ai/api/v1/chat/completions"
ANSWER = "**Answer:**"
SYSTEM = (
    "You help a care coordinator. Use the tools for plan rules and case notes; "
    "never guess them. Answer in two sentences."
)
PLAN = {
    "surgery": "Knee surgery needs prior approval. Silver HDHP deductible is $3,200.",
    "therapy": "Physical therapy: 20 visits a year, after the deductible.",
}
CASES = {"case-2207": "Silver HDHP, knee surgery on the 20th."}


def get_case(case_id):
    return CASES.get(case_id, "No such case.")


def get_plan_rule(topic):
    return PLAN.get(topic.lower(), "Not in the plan summary. Topics: " + ", ".join(PLAN))


def tool(name, description, arg):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": {arg: {"type": "string"}}, "required": [arg]},
    }}


TOOLS = [
    tool("get_case", "Read the notes for one case, e.g. case-2207.", "case_id"),
    tool("get_plan_rule", "Read a plan rule. Topics: surgery, therapy.", "topic"),
]
FUNCTIONS = {"get_case": get_case, "get_plan_rule": get_plan_rule}


def block(title, body):
    return f"**{title}**\n```text\n{body}\n```"


def describe(message):
    text = message.get("content") or ""
    for call in message.get("tool_calls") or []:
        text += f"[asks for tool] {call['function']['name']}({call['function']['arguments']})"
    return f"{message['role'].upper():<9} {text}"


def run_tool(call):
    try:
        return FUNCTIONS[call["function"]["name"]](**json.loads(call["function"]["arguments"] or "{}"))
    except (KeyError, TypeError, ValueError) as error:
        return f"Tool error: {error!r}"


class AgentXRay(Component):
    display_name = "Agent X-ray"
    description = "A small agent that shows everything sent to and from the model."
    icon = "scan-search"
    name = "AgentXRay"

    inputs = [
        MessageTextInput(name="question", display_name="Question"),
        SecretStrInput(name="api_key", display_name="OpenRouter API Key"),
        StrInput(name="model_name", display_name="Model", value="~google/gemini-flash-latest"),
        IntInput(name="window", display_name="Memory Window", value=6),
        BoolInput(name="raw", display_name="Show Raw JSON", value=False),
    ]
    outputs = [Output(name="trace", display_name="Trace", method="run_agent")]

    async def history(self):
        """Earlier questions and answers in this chat (not the traces)."""
        if not self.window:
            return []
        try:
            flow_id = uuid.UUID(str(self.graph.flow_id))
        except (ValueError, TypeError, AttributeError):
            flow_id = None
        stored = await aget_messages(
            session_id=self.graph.session_id, flow_id=flow_id, order="DESC", limit=self.window + 1
        )
        earlier = []
        for item in reversed(list(stored or [])):
            if item.sender == "User":
                earlier.append({"role": "user", "content": item.text})
            else:
                earlier.append({"role": "assistant", "content": item.text.split(ANSWER)[-1].strip()})
        if earlier and earlier[-1] == {"role": "user", "content": self.question}:
            earlier.pop()
        return earlier[-self.window:]

    def ask_model(self, payload):
        request = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers={
            "Authorization": "Bearer " + self.api_key,
            "Content-Type": "application/json",
        })
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            raise ValueError(f"Model call failed ({error.code}): {error.read().decode()[:500]}") from error
        except urllib.error.URLError as error:
            raise ValueError(f"Could not reach the model: {error.reason}") from error

    async def run_agent(self) -> Message:
        if not self.api_key:
            raise ValueError("Enter your OpenRouter API key.")
        recent = await self.history()
        new = [{"role": "user", "content": self.question}]
        trace = []
        for step in range(1, 7):
            messages = [{"role": "system", "content": SYSTEM}] + recent + new
            payload = {"model": self.model_name, "messages": messages, "tools": TOOLS}
            sent = "\n".join(describe(m) for m in messages)
            sent += "\nTOOLS     " + ", ".join(t["function"]["name"] for t in TOOLS)
            trace.append(block(f"Sent to model (call {step}, {len(messages)} messages)", sent))
            if self.raw:
                trace.append(block("Raw request", json.dumps(payload, indent=2)))

            reply = await asyncio.to_thread(self.ask_model, payload)
            message = reply["choices"][0]["message"]
            usage = reply.get("usage", {})
            tokens = f"{usage.get('prompt_tokens', '?')} tokens in, {usage.get('completion_tokens', '?')} out"
            trace.append(block(f"Model replied ({tokens})", describe(message)))
            if self.raw:
                trace.append(block("Raw reply", json.dumps(reply, indent=2)))

            new.append(message)
            if not message.get("tool_calls"):
                trace.append(f"{ANSWER} {message.get('content') or ''}")
                break
            for call in message["tool_calls"]:
                result = run_tool(call)
                line = f"{call['function']['name']}({call['function']['arguments']})\n-> {result}"
                trace.append(block("Our code ran the tool (not the model)", line))
                new.append({"role": "tool", "tool_call_id": call["id"], "content": result})
        else:
            trace.append(f"{ANSWER} Stopped: too many tool calls.")
        return Message(text="\n\n".join(trace))
