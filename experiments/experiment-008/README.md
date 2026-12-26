# Experiment 008: AI Agent Tool-Use Reliability

## 1. Research Question

Can we reliably test whether an AI agent understands a user's instruction, selects the correct tool, and uses it properly?

## 2. Objective

Build a controlled, rule-based simulated agent to investigate the reliability of instruction interpretation and tool execution.

The experiment separates instruction interpretation from tool execution so that each component can be tested independently.

This provides a baseline for future experiments using an actual Large Language Model (LLM).

## 3. Agent Architecture

The agent receives:
- A natural-language instruction.
- Two numeric inputs.

It then:

1. Interprets the instruction.
2. Identifies the requested operation.
3. Rejects unsupported, ambiguous or conflicting instructions.
4. Selects the appropriate tool.
5. Executes the operation.
6. Returns the result or an error message.

### Available tools

| Tool | Function |
|---|---|
| Addition | `add(a, b)` |
| Multiplication | `multiply(a, b)` |
| Subtraction | `subtract(a, b)` |

## 4. Software Structure

| File | Responsibility |
|---|---|
| `agent.py` | Instruction interpretation and tool execution |
| `developer.py` | Definitions of the three arithmetic tools |
| `tester.py` | End-to-end test cases |
| `test_runner.py` | Executes end-to-end tests |
| `test_interpretation.py` | Tests instruction interpretation independently |

## 5. Testing Strategy

Two levels of testing were implemented.

### A. Unit testing

The interpretation function was tested independently with 11 cases, including:

- Basic operation recognition.
- Alternative expressions such as "sum", "product" and "difference".
- Unsupported instructions.
- Ambiguous instructions.
- Conflicting instructions.
- Explicitly rejected operations.

### B. End-to-end testing

The complete agent was tested with 13 cases to verify that the correct tool was selected and executed.

## 6. Results

| Test suite | Passed | Failed |
|---|---:|---:|
| Instruction interpretation | 11 | 0 |
| End-to-end agent tests | 13 | 0 |
| **Total** | **24** | **0** |

All tests passed after refactoring.

## 7. Important Findings

### Finding 1: Correct tool selection does not guarantee correct execution

A deliberate defect was introduced in which the agent reported subtraction but actually executed multiplication.

The tests detected this error.

This demonstrates why testing the final result is as important as testing the selected tool.

### Finding 2: Ambiguous and conflicting instructions require rejection

The agent was designed to reject instructions where it could not identify exactly one valid operation.

### Finding 3: Language variations create interpretation challenges

Different expressions can represent the same intention.

Additional rules were needed to recognise phrases such as "sum", "product", "difference" and "instead of adding".

### Finding 4: Independent testing improves diagnosis

Separating interpretation tests from end-to-end tests makes it easier to identify whether a failure originates in instruction interpretation or tool execution.

## 8. Limitations

This experiment uses a rule-based interpreter, not an actual LLM.

It recognises predefined words and phrases. It does not genuinely understand natural language, context or user intent.

For example, an unfamiliar expression may not be recognised, even when its meaning is obvious to a human.

Passing the current tests therefore does not prove general reliability.

## 9. Next Research Direction

The next stage is to investigate an LLM-powered agent.

The objective will be to determine whether an LLM can interpret natural-language instructions more flexibly while maintaining reliable tool selection, execution and error handling.

The existing test framework provides a starting point for evaluating that agent.

## 10. Conclusion

Experiment 008 established a controlled baseline for studying agent tool-use reliability.

It demonstrated the importance of separating interpretation from execution, testing components independently, validating final outputs, and rejecting uncertain instructions.

The experiment also showed that passing a limited test suite is evidence of reliability, not proof of it.