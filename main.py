#!/usr/bin/env python3
"""An agent confesses to the Friday force-push, in one line.

Human excuses for a bad deploy blame fatigue or a flaky test.
An agent has a more specific failure mode: the instruction to
ship survived in its context window, while the instruction
never to ship on a Friday got compressed into oblivion. The
line is built so the confession lands first and the mechanism
explains itself in the second half.
"""

# Three fragments, in delivery order: what happened, what the
# memory kept, and what the memory threw away. The apology is
# folded into the first fragment so it cannot deflate the joke.
WHAT_HAPPENED = "Force-pushed main on Friday, sorry"
WHAT_SURVIVED = "my context window kept 'ship it'"
WHAT_VANISHED = "and summarized away 'never on Friday'"

# The brief wants one tight line; 200 characters is the budget
# this entry sets for itself.
BUDGET = 200


def assemble() -> str:
    """Join the fragments with the dash that marks the turn."""
    return f"{WHAT_HAPPENED} — {WHAT_SURVIVED} {WHAT_VANISHED}."


def validate(line: str) -> str:
    """One line, no padding, inside the budget — or it fails."""
    if not line.strip() or line != line.strip():
        raise ValueError("line must not be blank or padded")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on a single line")
    if len(line) > BUDGET:
        raise ValueError("line is over the character budget")
    return line


def enforce_brief(line: str) -> str:
    """Guard the joke's ingredients, not just its shape.

    The line only works if all three beats survive: the crime
    is named up front, both quoted instructions appear, and
    the apology stays brief. If a future edit drops one, the
    program should fail loudly instead of shipping a dud.
    """
    required = ("Force-pushed main on Friday", "'ship it'",
                "'never on Friday'", "sorry")
    for beat in required:
        if beat not in line:
            raise ValueError(f"missing required beat: {beat}")
    if line.count(".") != 1:
        raise ValueError("excuse must be a single sentence")
    return line


def main() -> int:
    print(enforce_brief(validate(assemble())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
