"""One-Shot TypeScript Prompt Formula (Akun 1) - REVISED.

Writes the reusable prompt formula to /output/entry.txt.
Stdlib only. No network. No atomic write: direct write + chmod 0o644.
"""

import os

ENTRY = """COPY-PASTE PROMPT: fill [BRACKETS], send.

ROLE: Senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL] with [STACK] for [USERS]. Ship [FEATURES, 3-7 bullets]. Nothing else.

ORDER: 1) types+exports first: name every type, fix every signature. 2) Code. 3) Tests. 4) Gates.

HARD RULES: strict:true; no any, `as any`, @ts-ignore, `!`, or unhandled promise; every function/export fully typed. Validate ALL input at the boundary: GET /expenses?month=2026-12 rejects a bad month with a typed error. Return a typed Result; never throw or swallow errors. Test every export incl. edge + failure paths. No TODO, placeholder, or dead code.

GATES (non-negotiable): `tsc --noEmit`, tests, build, lint - ALL green, zero errors/warnings.

VERIFY: typecheck -> tests -> build -> lint; fix failures; repeat until 4/4 green. PROOF BEFORE SHIPPED: paste all 4 outputs + files changed, then "SHIPPED: 4/4 gates green." No proof = not shipped.

VARIANTS: [MODE]=full (above) | minimal (drop tests, keep gates)."""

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
