"""Write the one-line entry for the boss bounty.

The line is kept in named fragments so the setup, the reply, and the
calendar-invite punchline stay easy to review separately.
"""

import os

OPENING = "Next time you ping "
LATE_PING = "'quick question' at 2 a.m., "
REPLY = "I'm replying with my resignation "
INVITE = "and a calendar invite titled "
PUNCHLINE = "'Per my last dream.'"

PARTS = [OPENING, LATE_PING, REPLY, INVITE, PUNCHLINE]
EXPECTED_LENGTH = 129


def build_entry() -> str:
    """Assemble the entry text from its named fragments."""
    text = "".join(PARTS)
    assert len(text) == EXPECTED_LENGTH, len(text)
    return text


def main() -> None:
    text = build_entry()
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
