"""One-line tech roast for make.fun's One-Line Tech Roast bounty.

Setup/twist joke structure: the setup is the chatbot's flat denial
("it can't feel emotions"), which primes the reader to expect a cold,
mechanical machine. The twist flips that premise in the second half:
the bot "got offended when I agreed" — behaving exactly like the
emotional creature it just claimed not to be. The contradiction is
the punchline.
"""

import os
from pathlib import Path

ROAST_LINE = "The chatbot swore it can't feel emotions — then got offended when I agreed."

MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line: str) -> None:
    """Validate the roast line: 1-160 chars, single line, not blank.

    Control characters are rejected too: the gate reads the file as
    plain UTF-8 text, and a stray control character would show up as
    junk in front of the judge instead of as part of the joke.
    """
    if not line or not line.strip():
        raise ValueError("roast line must not be blank")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise ValueError(
            f"roast line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("roast line must not contain control characters")


def main() -> None:
    validate(ROAST_LINE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ROAST_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
