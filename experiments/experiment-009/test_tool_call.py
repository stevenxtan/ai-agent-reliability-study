import ollama
from agent_logic import execute_tool
from validation import (
    validate_result,
    validate_tool_selection,
    validate_arguments
)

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
print("\nRequested tool:", response.message.tool_calls[0].function.name)

# Execute the requested tool

tool_call = response.message.tool_calls[0]

tool_is_correct = validate_tool_selection(
    tool_call.function.name,
    expected_tool
)

print("Tool selection validation:", tool_is_correct)
print("Requested arguments:", response.message.tool_calls[0].function.arguments)

expected_a = 15
expected_b = 6

arguments = tool_call.function.arguments

arguments_are_correct = validate_arguments(
    arguments,
    expected_a,
    expected_b
)
print("Argument validation:", arguments_are_correct)

if not tool_is_correct:
    print("ERROR: Incorrect tool selected.")
    print("Tool execution blocked.")
    raise SystemExit

if not arguments_are_correct:
    print("ERROR: Incorrect arguments.")
    print("Tool execution blocked.")
    raise SystemExit
arguments = tool_call.function.arguments

if "object" in arguments:
    arguments = arguments["object"]



try:
    result = execute_tool(
        tool_call.function.name,
        arguments
    )

except ValueError as error:
    print("Tool execution error:", error)
    raise SystemExit

print("Tool execution result:", result)

is_valid = validate_result(
    tool_call.function.name,
    arguments["a"],
    arguments["b"],
    result
)

print("Validation result:", is_valid)

if is_valid:
    messages.append({
        "role": "tool",
        "tool_name": tool_call.function.name,
        "content": str(result)
        #"content":"91"
    })

    final_response = ollama.chat(
        model="qwen2.5:1.5b",
        options={"temperature": 0},
        messages=messages
    )

    print("Final answer from LLM:")
    print(final_response.message.content)

else:
    print("ERROR: Tool result failed validation.")
    print("Final answer blocked.")