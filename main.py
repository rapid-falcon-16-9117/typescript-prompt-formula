import os

FORMULA = """Build <APP> with <STACK>. Act as a senior TypeScript engineer shipping production code in one shot.

NON-NEGOTIABLES
- strict mode on; no any, no @ts-ignore, no unknown casts. Every function, prop and return typed.
- Every failure path handled: Result or try/catch with a user-facing message. No silent catches, no TODOs.
- Tests for every public function and every error branch; no untested code ships.
- Commands: npm run typecheck, npm run lint, npm test - all must pass before you call it done.

VERIFY BEFORE YOU SAY DONE
1. Run the three commands above; paste their full output.
2. List every file you created or changed, with one line each on what it does.
3. State the one riskiest assumption you made and how you tested it.
Do not claim the app is shipped until all three are shown.

VARIANTS - Small app: drop e2e tests. API: add contract tests for every endpoint. UI: add an accessibility pass."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
n = len(FORMULA)
assert 1 <= n <= 1000, f"entry.txt must be 1-1000 characters, got {n}"
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(FORMULA)
print(f"entry.txt written: {n} characters")
