---
name: text-utils
description: Text manipulation and analysis utilities for transforming and working with text content
---

# Text Utils Skill

A comprehensive text manipulation and analysis skill. Use this for transforming text, counting, case conversion, and more.

## Usage Instructions

1. Determine what text operation is needed
2. Use the `execute_skill` tool with skill_name="text-utils"
3. Provide the operation and text in the params JSON

## Supported Operations

- `uppercase`: Convert text to UPPERCASE
- `lowercase`: Convert text to lowercase
- `capitalize`: Capitalize first letter of each word
- `reverse`: Reverse the text
- `count`: Count characters, words, and lines
- `truncate`: Truncate text to a maximum length
- `slugify`: Convert text to URL-friendly slug
- `extract-emails`: Extract email addresses from text

## Examples

**Convert to uppercase:**
```
execute_skill("text-utils", {"operation": "uppercase", "text": "hello world"})
Result: "HELLO WORLD"
```

**Count text stats:**
```
execute_skill("text-utils", {"operation": "count", "text": "Hello world! How are you?"})
Result: {"characters": 25, "words": 5, "lines": 1}
```

## Guidelines

- Always provide the `text` parameter
- For `truncate`, you can optionally provide `maxLength` (default 50) and `suffix` (default "...")
- Empty text input will return empty/zero results
