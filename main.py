"""One Line: The Funniest Excuse for Being Late.

Writes one line, at most 200 characters, to entry.txt in the output
directory: a deadpan excuse for being late.

Craft, from this bounty's judge brief (one funny excuse, a punchline
you get in two seconds, concrete and absurd rather than generic, an
excuse nobody would dare say out loud delivered without winking, and
shorter and cleaner) and the pattern of similar finished one-line
bounties (first-person confession, a specific detail, a twist in the
final clause): earlier drafts about alarms, GPS recalculating and a
cat sitting on the keys were dropped as too plausible -- alarms and
traffic are what everyone says. The kept line starts with a small
rudeness anyone might commit, cutting through a funeral procession,
adds one concrete detail (the fourth coffin handle, not just a
handle), and turns at the end: the shortcut did not save time, it
recruited him, and the obligation runs until Thursday. The deadpan
"until Thursday" is the punchline, so nothing follows it.
"""

import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Sorry I'm late: I cut through a funeral procession, got handed "
    "the fourth coffin handle, and I'm a pallbearer until Thursday."
)


def validate(line: str) -> str:
    """Return the line unchanged, or fail before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1 to 200 characters")
    if "\n" in line:
        raise ValueError("line must be one line")
    # Clean spacing: the deadpan delivery has no stumble in it.
    if "  " in line or line != line.strip():
        raise ValueError("line must have clean spacing")
    # It opens as an apology, the way the excuse would actually be said.
    if not line.startswith("Sorry I'm late:"):
        raise ValueError("line must open with the apology")
    # The small rudeness that starts the trouble.
    if "cut through a funeral procession" not in line:
        raise ValueError("line must keep the procession")
    # One concrete detail: the fourth handle, not just a handle.
    if "the fourth coffin handle" not in line:
        raise ValueError("line must keep the fourth handle")
    # The turn: the shortcut recruited him, and it ends on the date.
    if not line.endswith("I'm a pallbearer until Thursday."):
        raise ValueError("line must end on the pallbearer turn")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
