# Ralph Loop Rules & Guidelines

## Overview
The Ralph Loop is a self-correcting agent mechanism that iteratively improves code quality through a cycle of generation, validation, and fixing.

## Modes

### 1. Minimal (Background)
- **Trigger**: Automatic after code generation (if enabled).
- **Scope**: Syntax errors, import issues.
- **Cost**: Low (~$0.05).
- **Gates**: `build_success`.
- **Usage**: `antigravity fix file.py --with-loop=minimal`

### 2. Standard (Interactive)
- **Trigger**: Explicit opt-in.
- **Scope**: Logic bugs, refactoring, basic tests.
- **Cost**: Medium (~$0.20).
- **Gates**: `build_success`, `lint_pass`.
- **Usage**: `antigravity fix file.py --with-loop=standard`

### 3. Deep (Audit)
- **Trigger**: Explicit high-assurance request.
- **Scope**: Security, architecture, extensive tests.
- **Cost**: High (~$0.60).
- **Gates**: All available gates.
- **Usage**: `antigravity fix file.py --with-loop=deep`

## Best Practices
- **Start Small**: Use `minimal` mode for quick fixes.
- **Monitor Costs**: The Token Tracker shows estimated costs per session.
- **Quality Gates**: Ensure your code can actually pass the gates (e.g., have a valid build setup) before running Deep mode.
- **Rate Limits**: Be aware of API rate limits, especially on the Free tier.

## Troubleshooting
- **API Key**: Ensure `GEMINI_API_KEY` is set in `.gemini/.env`.
- **Dependencies**: Requres `google-generativeai` package.
- **Quota Exceeded**: If you see 429 errors, wait a few minutes or switch to a paid tier.
