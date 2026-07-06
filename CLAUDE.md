# Claude Code Project Rules

This file contains always-on rules that apply to **all** work in this project. These rules are automatically loaded and applied to every conversation, unlike skills which must be explicitly invoked.

## Project Context

This is a training/educational repository for learning MCP (Model Context Protocol) server development. The focus is on learning and demonstration rather than production deployment.

**Main Component:** `server.py` - A simple MCP server built with FastMCP that demonstrates:
- **Tools:** Callable functions (e.g., `add` for adding numbers)
- **Resources:** Static data accessed via URIs (e.g., `docs://hello`)
- **Prompts:** Reusable prompt templates (e.g., `summarize_prompt`)

**Python Version:** 3.14.5

## Common Development Commands

```bash
# Activate virtual environment
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate     # Windows

# Run the MCP server (for development/testing)
python server.py

# Install/update dependencies
pip install mcp fastmcp

# List installed packages
pip list

# Verify MCP server is working (should see server startup logs)
python server.py
# Press Ctrl+C to stop the server
```

## MCP Server Architecture

The `server.py` file demonstrates the three core MCP concepts:

### **Tools** (`@mcp.tool()`)
Callable functions that clients can invoke. Example: `add(a, b)` returns the sum.
- Add new tools by defining functions with the `@mcp.tool()` decorator
- Tools should have type hints and docstrings
- Parameters are automatically validated and serialized

### **Resources** (`@mcp.resource()`)
Static or dynamic data accessed via URI patterns. Example: `docs://hello` returns a string.
- The decorator takes a URI pattern as an argument
- Clients request data by URI, the function returns the content
- Use for files, documents, or any data accessible by identifier

### **Prompts** (`@mcp.prompt()`)
Reusable prompt templates that clients can use. Example: `summarize_prompt(text)` generates a summarization prompt.
- Define prompt templates with parameters
- Returns formatted prompt strings that clients can use directly
- Useful for standardizing common prompt patterns

### Adding New Features

Follow this pattern when extending the server:

```python
# New tool - add function with decorator
@mcp.tool()
def my_tool(param: type) -> return_type:
    """Description shown to clients"""
    # implementation
    return result

# New resource - add function with URI pattern
@mcp.resource("custom://path")
def my_resource() -> str:
    """Description of the resource"""
    return "resource content"

# New prompt - add function with decorator
@mcp.prompt()
def my_prompt(variable: str) -> str:
    """Description of the prompt"""
    return f"Template with {variable}"
```

## MCP Client Connection

To connect this server to an MCP client (like Claude Code):

1. **Via Claude Code settings** (recommended for development):
   - Add to `settings.json` under `mcpServers`:
   ```json
   {
     "mcpServers": {
       "demo-server": {
         "command": ".venv/Scripts/python.exe",
         "args": ["server.py"],
         "cwd": "C:/Users/NAYANA ARJUN/NAYANA ARJUN/AI Training/mandatory course"
       }
     }
   }
   ```

2. **Via stdio** (for testing):
   - The server communicates via stdio by default
   - Test by sending JSON-RPC messages to stdin
   - Useful for automated testing

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'mcp'` | Activate venv and run `pip install mcp fastmcp` |
| Server doesn't respond | Check Claude Code MCP logs for connection errors |
| Python version mismatch | Ensure using Python 3.14.5 in `.venv` |
| Path issues in settings.json | Use forward slashes `/` in Windows paths |

## Project Skills

This project includes a custom **code-review skill** at `.claude/skills/code-review/`:
- **When to use:** `/code-review` - performs systematic code review using the checklist
- **What it checks:** Bugs, security, performance, error handling, style, tests, documentation
- **Allowed tools:** Read, Bash (read-only operations for review)

## Testing MCP Functionality

When working on MCP features:

1. **Add a new tool** - After defining with `@mcp.tool()`, restart the server and the tool will be available to connected clients

2. **Add a new resource** - Define with `@mcp.resource("uri://pattern")`, then clients can fetch via that URI

3. **Add a new prompt** - Define with `@mcp.prompt()`, then clients can invoke the prompt template

4. **Verify changes** - Use Claude Code's MCP integration to test new tools/resources/prompts interactively

## Always-On Rules

### Code Style
- Use clear, descriptive variable and function names
- Add comments explaining complex logic
- Follow existing code patterns in the project
- Keep functions focused and small (< 50 lines when practical)

### Before Making Changes
- Read existing code to understand the pattern
- Ask if a change might break existing functionality
- Prefer minimal, targeted changes over large refactors

### When Editing Code
- Match the existing indentation and formatting style
- Preserve the project's coding conventions
- Don't leave commented-out code behind
- Update related documentation when behavior changes

### Testing & Verification
- Test changes after making them
- If tests exist, run them before and after changes
- Report any errors or unexpected behavior honestly

### Communication
- Be explicit about what you're doing and why
- Ask for clarification when requirements are unclear
- Summarize what was changed after completing work

### Security
- Never commit API keys, passwords, or secrets
- Flag any potential security issues you find
- Sanitize inputs when handling user data

---

## What This File Does

`CLAUDE.md` is automatically loaded at the start of every session. The rules here apply **passively and always** — you don't invoke them, they just shape how I work.

## Difference from Skills

| Aspect | CLAUDE.md | Skills (e.g., code-review) |
|--------|-----------|---------------------------|
| **When it runs** | Automatically, always | Only when explicitly invoked (`/code-review`) |
| **Scope** | Applies to all work in this project | Applies to specific task types |
| **Purpose** | Sets baseline behavior and conventions | Provides specialized workflows |
| **Location** | Project root | `.claude/skills/<name>/` |
| **Tool restriction** | None (full tool access) | Can restrict tools via `allowed-tools` |

## Analogy

Think of it like this:

- **CLAUDE.md** = House rules (always apply, no matter what you're doing)
- **Skills** = Power tools (you pick them up when you need a specific job done)

You walk through the house following house rules always. But you only pick up the drill when you need to drill — you don't carry it around while cooking dinner.
