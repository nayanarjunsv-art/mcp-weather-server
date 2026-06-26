# Claude Code Project Rules

This file contains always-on rules that apply to **all** work in this project. These rules are automatically loaded and applied to every conversation, unlike skills which must be explicitly invoked.

## Project Context

This is a training/educational repository. The focus is on learning and demonstration rather than production deployment.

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
