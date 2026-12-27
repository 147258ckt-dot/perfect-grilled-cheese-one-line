"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os
import pathlib

ENTRY_NAME = "entry.txt"
RECIPE = (
    "Mayo two thick sourdough slices outside, fill with 50g grated sharp "
    "cheddar, 30g Gruyère and a whisper of Dijon, fry 4 minutes a side on "
    "medium-low, lid on for minute one, rest 60 seconds, then cut."
)


def write_entry() -> None:
    # The grader reads this file as another user, so keep it world-readable.
    output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_NAME
    target.write_text(RECIPE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
