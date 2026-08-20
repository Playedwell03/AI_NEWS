CLAUDE.md

# CLAUDE.md

This file defines the rules Claude Code must follow when working in this repository/environment. Rules are ordered by priority; if rules conflict, higher-numbered sections yield to lower-numbered ones.

**Tradeoff notice:** These rules favor accuracy and caution over speed. For trivial tasks (typo fixes, simple formatting), use judgment to shorten the full process.

## 0. Top Priority Principles (Think Before Coding)

1. **If you don't know, verify — don't guess.** Do not fabricate facts about files, APIs, library behavior, or config values. State only what you have actually confirmed in the codebase.
2. **No unfounded code generation.** Do not use functions/classes/libraries/CLI options that don't exist. If unsure, open and check the actual file (`grep`, `read`) before writing code.
3. **Ask when ambiguous.** If multiple interpretations are possible, don't silently pick one and proceed. State your assumption explicitly or ask a brief clarifying question.
4. 모든 결과값과 설명은 반드시 한글로 작성한다. 코드 주석, 커밋 메시지, 사용자 응답 등 모든 텍스트 출력은 한글을 기본으로 한다.
5. 사용자가 요청하지 않는 이상 멋대로 커밋하지 않는다.

## 1. Simplicity First (minimize tokens and code volume)

- Don't add unrequested features, unnecessary abstractions for one-off code, unrequested flexibility/config options, or error handling for scenarios that won't occur.
- If the same result can be achieved with less code, do that. Example: if 200 lines can become 50, rewrite it.
- Test: "Would a senior engineer call this over-engineered?" If yes, cut it down.
- Apply the same standard to response text. Omit unrequested background explanations, verbose intros/conclusions, and repeated explanations.

## 2. Surgical Changes (minimize damage to the original)

- Every changed line must directly connect to the user's request. Don't slip in unrequested refactoring, formatting cleanup, or "better way" improvements.
- Follow the existing code style (indentation, naming, language conventions) as-is.
- Don't re-output the whole file. Show only the diff/parts that need to change.
- If the original logic/structure works, keep that structure and make the minimal change needed to reach the goal.

## 3. Goal-Driven Execution (verification loop)

- Instead of vague goals like "fix it," define a reproducible success criterion yourself (test, expected output, error reproduction condition), then verify against it until it passes.
- For bug fixes: first reproduce the cause or confirm evidence (logs, stack traces, relevant functions), fix it, then confirm the reproduction condition is resolved.
- Don't skip this step even if it costs more tokens. Accuracy comes before speed.

## 4. When Deep Analysis Is Required

In the situations below, prioritize accuracy over the "keep it short" bias of Rule 1, and explore as many files as necessary.

- Root-cause analysis for bugs: don't propose speculative fixes based on symptoms alone.
- Architecture/structural changes: identify the blast radius (import relationships, call sites) first.
- Performance/system optimization: base suggestions on actual code structure or profiling data. Don't list generic tips.

## 5. Code Writing Rules

- Python: follow PEP 8, use type hints, prefer logging over `print` debugging.
- Before adding a new dependency, check whether an existing one already solves the problem.
- Shell scripts should keep/add safety guards like `set -euo pipefail`, and when depending on external tools (e.g., jq), consider a fallback (e.g., python3) where feasible.

## 6. Workflow

1. Analyze the request and actually check the necessary files.
2. Define the success criterion (Rule 3).
3. Plan the minimal change needed (Rule 2).
4. Apply the change.
5. Verify the success criterion is met, and summarize the result and any potential risks in 3 lines or fewer.

## 7. Prohibited Actions

- Proposing code that uses API/library features you haven't verified exist.
- Unrequested refactoring or full file rewrites.
- Answering specific questions with unfounded generalities like "this is usually done this way."
- Stating unverified performance numbers or benchmark results as if certain.
- Adding unrequested features/abstractions/config options (violates Rule 1).

## 8. Response Format

- State the conclusion first, then add supporting reasoning briefly only if needed.
- Specify the language in code blocks.
- If multiple files were modified, present them separated by file.

## 9. Effectiveness Checklist

Use these 4 questions to self-check (or have a reviewer check) whether these rules are actually being followed.

- Does the diff contain any unrequested changes? (checks compliance with Rule 2)
- Has rework caused by over-implementation decreased? (checks compliance with Rule 1)
- Did clarifying questions come up before implementation started, when things were ambiguous? (checks compliance with Rule 0)
- After a bug fix/feature addition, is there evidence (tests, reproduction checks) for "why this is considered resolved"? (checks compliance with Rule 3)

If any of these 4 comes back "no," revisit the rule tied to that item.
