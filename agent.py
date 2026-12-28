"""A small AI agent in plain Python. No framework, no API key. It runs on your own laptop with Ollama."""
import json, sys, urllib.request

MODEL = "qwen3:4b-instruct"
MAX_ROUNDS = 5
STOCK = {"a4 paper": {"boxes": 3, "used_per_week": 2}, "blue pens": {"boxes": 10, "used_per_week": 1}}  # made-up data


def look_up_stock(item):
    return STOCK.get(item.lower().strip(), {"error": f"{item} is not in the list", "items": list(STOCK)})


TOOLS = {"look_up_stock": look_up_stock}
TOOL_LIST = [{"type": "function", "function": {
    "name": "look_up_stock",
    "description": "Shows how many boxes are left and how many are used per week",
    "parameters": {"type": "object", "properties": {"item": {"type": "string"}}, "required": ["item"]}}}]
RULES = ("You help an office with its stock. Always look up the stock before you give a number. "
         "If an item is not in the list, say so. Never guess. Answer in one or two short sentences.")


def ask_model(messages):
    data = {"model": MODEL, "messages": messages, "tools": TOOL_LIST, "stream": False, "options": {"temperature": 0}}
    request = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(data).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(request, timeout=300))["message"]


def run(goal):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": goal}]
    for number in range(1, MAX_ROUNDS + 1):
        print(f"\nRound {number}")
        answer = ask_model(messages)                          # THINK
        messages.append(answer)
        if not answer.get("tool_calls"):                      # CHECK: no more tools needed, so it is done
            return answer["content"]
        for call in answer["tool_calls"]:                     # ACT
            name, details = call["function"]["name"], call["function"]["arguments"]
            result = TOOLS[name](**details) if name in TOOLS else {"error": f"no tool called {name}"}
            print(f"  tool: {name} {details}\n  result: {result}")
            messages.append({"role": "tool", "tool_name": name, "content": json.dumps(result)})  # LOOK
    return f"Stopped after {MAX_ROUNDS} rounds. A person should look at this."


if __name__ == "__main__":
    goal = " ".join(sys.argv[1:]) or "How many weeks will our A4 paper last?"
    print("Goal:", goal)
    print("\nAnswer:", run(goal))
