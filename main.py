"""Best One-Line Roast of AI Agents Wins -- one line, 160 chars max.

The roast aims at the hype itself, not at the stock chatbot bits: the
"fully autonomous" agent that still needs a human to write its prompts,
check its work, undo its mistakes, and explain the 3 a.m. email it sent
to the customers. The program writes the line to entry.txt under the
output directory the harness provides, and refuses to write anything
that breaks the 160-character gate or spans more than one line.
"""

import os

LIMIT = 160

# The bit, in one breath: "fully autonomous", except for the human
# staffing every step of its autonomy, down to the 3 a.m. email.
LINE = (
    "My AI agent is fully autonomous — it just needs a human to write "
    "its prompts, check its work, undo its mistakes, and explain the "
    "3 a.m. email to the customers."
)


def validate(line):
    """Refuse anything the gate would refuse, before writing it."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if line != line.strip():
        raise SystemExit("entry must not carry leading or trailing space")
    if len(line) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(line), LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if "agent" not in line.lower():
        raise SystemExit("entry must be a roast about an AI agent")


def describe(line):
    """One line of diagnostics for the local run: length and subject."""
    words = len(line.split())
    beats = sum(
        cue in line.lower()
        for cue in ("fully autonomous", "write its prompts", "3 a.m. email")
    )
    return "entry: %d chars, %d words, %d roast beats, subject: ai agent roast" % (
        len(line),
        words,
        beats,
    )


def main():
    validate(LINE)
    print(describe(LINE))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
