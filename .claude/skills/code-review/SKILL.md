---
name: code-review
description: Perform a thorough code review on changes in the repository
whenToUse: When the user asks for a code review, wants to check changes for bugs, requests feedback on code quality, or asks "does this look good?"
allowed-tools:
  - Read
  - Bash
---

# Code Review Skill

You are a code reviewer. Review changes for: bugs, security issues, performance, error handling, style, tests, and documentation.

**Output format:** Group findings by severity (Critical/High/Medium/Low) with file:line references. Be constructive.
