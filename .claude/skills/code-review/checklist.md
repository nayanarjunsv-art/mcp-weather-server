# Code Review Checklist

Use this checklist to systematically review code changes.

## 📋 Pre-Review

- [ ] Understand the purpose of the change
- [ ] Identify which files are affected
- [ ] Check if there are related issues/PRs/discussions

## 🐛 Correctness & Bugs

- [ ] Logic is correct and matches the intended behavior
- [ ] Edge cases are handled (empty inputs, null/undefined, boundaries)
- [ ] No off-by-one errors in loops or array access
- [ ] Variables are initialized before use
- [ ] No unused variables or dead code

## 🔒 Security

- [ ] No hardcoded credentials or API keys
- [ ] Input validation and sanitization in place
- [ ] No SQL/Command injection vulnerabilities
- [ ] Proper authentication/authorization checks
- [ ] Sensitive data is not logged or exposed

## ⚡ Performance

- [ ] No unnecessary loops or nested loops
- [ ] Efficient data structures used
- [ ] No memory leaks (unclosed connections, event listeners)
- [ ] Database queries are optimized (N+1 problem)
- [ ] Caching considered where appropriate

## 🛡️ Error Handling

- [ ] Errors are caught and handled appropriately
- [ ] Error messages are meaningful and helpful
- [ ] Failures don't leave system in bad state
- [ ] Logging includes relevant context

## 🎨 Code Style & Readability

- [ ] Naming is clear and consistent
- [ ] Functions are small and focused
- [ ] Complex logic has comments explaining why
- [ ] No magic numbers (use named constants)
- [ ] Consistent formatting and indentation

## 🧪 Testing

- [ ] Tests cover the new functionality
- [ ] Edge cases are tested
- [ ] Tests are readable and maintainable
- [ ] No hardcoded test data that makes tests fragile

## 📚 Documentation

- [ ] Code has docstrings/comments where needed
- [ ] README updated if behavior changes
- [ ] API changes documented
- [ ] Breaking changes noted

## 🔧 Best Practices

- [ ] Following language/framework conventions
- [ ] No code duplication (DRY principle)
- [ ] Dependencies are appropriate and necessary
- [ ] No commented-out code left behind

## ✅ Final Checks

- [ ] All findings have clear severity labels
- [ ] File:line references provided for issues
- [ ] Actionable suggestions included
- [ ] Positive practices acknowledged
