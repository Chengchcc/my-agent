---
name: calculator
description: Perform mathematical calculations including basic arithmetic, percentages, and more complex operations
---

# Calculator Skill

A powerful calculator skill that can perform various mathematical operations. Use this whenever you need to compute numerical values.

## Usage Instructions

1. Identify the mathematical operation needed
2. Use the `execute_skill` tool with skill_name="calculator"
3. Provide the operation and inputs in the params JSON

## Supported Operations

- `add`: Add two numbers (a + b)
- `subtract`: Subtract two numbers (a - b)
- `multiply`: Multiply two numbers (a * b)
- `divide`: Divide two numbers (a / b)
- `power`: Raise a number to a power (a ^ b)
- `percentage`: Calculate percentage of a number (value, percentage)

## Examples

**Basic addition:**
```
execute_skill("calculator", {"operation": "add", "a": 5, "b": 3})
Result: 8
```

**Calculate percentage:**
```
execute_skill("calculator", {"operation": "percentage", "value": 200, "percentage": 15})
Result: 30
```

## Guidelines

- Always use this skill for mathematical calculations instead of estimating
- Division by zero will return an error
- Results are returned as numbers (not formatted strings)
