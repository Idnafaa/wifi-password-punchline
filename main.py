"""Wi-Fi Password Punchline Sprint entry.

Candidates considered:
1. "I changed the Wi-Fi password to kick out the neighbors; now they're
   the only ones who remember it, so I knock."
2. "The router calls our Wi-Fi password too weak - brave talk from a
   box that loses to a closed door."
3. "The Wi-Fi password lives on a sticky note under the router, so
   every guest starts the visit on their knees, unplugging us."
4. "Our Wi-Fi password is on the fridge, under the router, and in a
   photo - the only place it isn't is anyone's memory."
5. "Changing the Wi-Fi password kicked out the neighbors, both TVs,
   the printer, and the last of my patience."

Winner: candidate 1. It is unmistakably about a Wi-Fi password, the
lock-out plan reverses into dependence on the very neighbors it meant
to exclude, and the final two words land the picture without any
extra setup. It is short enough to repeat to a friend verbatim.
"""

import os
from pathlib import Path

PUNCHLINE = (
    "I changed the Wi-Fi password to kick out the neighbors; "
    "now they're the only ones who remember it, so I knock."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def checked_entry() -> str:
    """Return the punchline after enforcing the sealed gate locally."""
    text = PUNCHLINE
    text.encode("utf-8")  # gate requires UTF-8 text
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    return text


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the punchline.
    (target / "entry.txt").write_bytes(checked_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
