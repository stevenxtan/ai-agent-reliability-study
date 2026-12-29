import ollama
from agent_workflow import process_tool_call

user_instruction = "Multiply 15 by 6 using the multiply tool."
expected_tool = "multiply"


response = ollama.chat(
    model="qwen2.5:1.5b",
    options={"temperature": 0},
    messages=[
        {
            "role": "user",
            "content": "Multiply 15 by 6 using the multiply tool."
        }
    ],
    tools=[
        {
            "type": "function",
            "function": {
                "name": "multiply",
                "description": "Multiply two numbers",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "integer"},
                        "b": {"type": "integer"}
                    },
                    "required": ["a", "b"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "add",
                "description": "Add two numbers",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "integer"},
                        "b": {"type": "integer"}
                    },
                    "required": ["a", "b"]
                }
            }
        }
    ]
)


messages = [
    {
        "role": "user",
        "content": "Multiply 15 by 6 using the multiply tool."
    },
    response.message
]
print(response)


# Process the requested tool call

tool_call = response.message.tool_calls[0]

print("\nRequested tool:", tool_call.function.name)
print("Requested arguments:", tool_call.function.arguments)

expected_a = 15
expected_b = 6

arguments = tool_call.function.arguments

if "object" in arguments:
    arguments = arguments["object"]

is_valid, status, result = process_tool_call(
    tool_call.function.name,
    arguments,
    expected_tool,
    expected_a,
    expected_b
)

print("\nWorkflow status:", status)

if is_valid:

    print("Tool execution result:", result)

    messages.append({
        "role": "tool",
        "tool_name": tool_call.function.name,
        "content": str(result)
    })

    final_response = ollama.chat(
        model="qwen2.5:1.5b",
        options={"temperature": 0},
        messages=messages
    )

    print("\nFinal answer from LLM:")
    print(final_response.message.content)

else:

    print("ERROR: Tool execution rejected.")
    print("Final answer blocked.")