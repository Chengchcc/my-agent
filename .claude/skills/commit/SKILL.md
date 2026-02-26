---
name: commit
description: Helps with Git operations - checking status, staging files, and creating commits. Use this when the user wants to check changes, stage files, or make a Git commit.
---

# Git Commit Skill

Helps with Git operations - checking status, staging files, and creating commits.

## When to Use This Skill

Use this skill when the user:

- Asks to "commit" changes
- Wants to check git status or see what's changed
- Asks to "stage" or "add" files
- Wants to see a diff of changes
- Mentions "git commit" or similar Git operations

## How to Help with Git Operations

### Step 1: Check the Current Status

Always start by checking the git status to understand what's changed:

```bash
git status
```

### Step 2: Review Changes (Optional but Recommended)

Show the user what has changed:

```bash
git diff
```

Or for staged changes:

```bash
git diff --cached
```

### Step 3: Stage Files

Stage files for commit. You can stage specific files or all changes:

**Stage specific files:**
```bash
git add <file1> <file2>
```

**Stage all changes:**
```bash
git add -A
```

### Step 4: Create the Commit

Create a commit with a meaningful message. The user may provide a message, or you can help them write one based on the changes:

```bash
git commit -m "Your commit message here"
```

**Commit message best practices:**
- Use present tense ("Add feature" not "Added feature")
- Be concise but descriptive
- Reference issues if applicable

### Quick Workflow Example

```
User: "Commit my changes"

1. git status  # See what's changed
2. git diff    # Review the changes
3. git add -A  # Stage everything
4. git commit -m "Describe the changes"
```

## Common Git Commands

| Command | Purpose |
|---------|---------|
| `git status` | Show working tree status |
| `git diff` | Show changes between commits |
| `git add <files>` | Add files to staging |
| `git add -A` | Stage all changes |
| `git commit -m "message"` | Create commit |
| `git log -1` | Show latest commit |

## Guidelines

1. **Always check status first** - Know what you're committing
2. **Review changes when possible** - Show the user what they're committing
3. **Ask for a commit message** if none is provided
4. **Stage files explicitly** when only certain files should be committed
5. **Use `git add -A`** for simplicity when all changes should be committed
