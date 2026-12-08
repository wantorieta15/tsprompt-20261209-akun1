"""One-Shot TypeScript Prompt Formula (Akun 1).

Writes the reusable prompt formula to /output/entry.txt.
Stdlib only. No network. No atomic write: direct write + chmod 0o644.
"""

import os

ENTRY = """COPY-PASTE PROMPT - fill [BRACKETS], send.

ROLE: You are a senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL] with [STACK]. Ship [FEATURES, 3-7 bullets]. Users: [USERS]. No extra features.

HARD RULES:
1. Strict typing: strict:true; no any, no `as any`, no @ts-ignore, no `!`; every function and export fully typed; no unhandled promise.
2. Errors explicit: validate every input at the boundary; return a typed Result/error, never throw across boundaries, never swallow errors.
3. Tests: unit-test every exported function, incl. edge cases and failure paths.
4. Gates: `tsc --noEmit`, tests, build and lint must ALL pass with zero errors and zero warnings.

VERIFY LOOP: run typecheck -> tests -> build -> lint; fix every failure; repeat until all four are green. PROOF BEFORE SHIPPED: paste the 4 command outputs, list files changed, then write "SHIPPED: all 4 gates green." No proof = not shipped.

EXAMPLE: [APP]=expense tracker -> typed src/ modules + tests + 4 green gates."""

ENTRY = ENTRY.strip() + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
