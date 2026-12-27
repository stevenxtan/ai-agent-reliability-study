
import ollama

def multiply(a, b):
    return a * b

def add(a, b):
    return a + b

response = ollama.chat(
    model="qwen2.5:1.5b",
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
print("\nRequested tool:", response.message.tool_calls[0].function.name)
print("Requested arguments:", response.message.tool_calls[0].function.arguments)

# Execute the requested tool

tool_call = response.message.tool_calls[0]

arguments = tool_call.function.arguments

if "object" in arguments:
    arguments = arguments["object"]

if tool_call.function.name == "multiply":
    result = multiply(arguments["a"], arguments["b"])

elif tool_call.function.name == "add":
    result = add(arguments["a"], arguments["b"])

else:
    result = "Unknown tool"

print("Tool execution result:", result)

messages.append({
    "role": "tool",
    "tool_name": tool_call.function.name,
    "content": str(result)
})
final_response = ollama.chat(
    model="qwen2.5:1.5b",
    messages=messages
)

print("Final answer from LLM:")
print(final_response.message.content)