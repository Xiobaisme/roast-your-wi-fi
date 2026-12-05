#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Assembles a single merciless roast of the author's Wi-Fi from named
sentence parts and writes it to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library only; fully
deterministic.
"""

import os

# Named parts of the roast, in order. The em-dash clause is kept as its
# own part so the punctuation of the punchline is explicit, not buried
# inside one long literal.
PARTS = {
    "setup": (
        "My Wi-Fi only works if I stand on one leg beside the fridge, "
        "cradling the router like a newborn and whispering the password "
        "like a prayer"
    ),
    "turn": "\u2014",
    "punchline": " and it still buffers out of spite.",
}

ORDER = ("setup", "turn", "punchline")

MAX_CHARS = 180


def build_roast(parts, order):
    """Join the named parts in order, single-spaced where needed.

    The turn part (em dash) joins the setup with a leading space only:
    the punchline part carries its own leading space, so no double
    spacing can creep in.
    """
    joined = []
    for key in order:
        piece = parts[key]
        if key == "turn":
            joined.append(" " + piece)
        else:
            joined.append(piece)
    return "".join(joined)


def check_length(line):
    """Refuse to write a roast over the competition's character cap."""
    if len(line) > MAX_CHARS:
        raise ValueError(
            "roast is %d chars, over the %d-char limit" % (len(line), MAX_CHARS)
        )


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path, line):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    line = build_roast(PARTS, ORDER)
    check_length(line)
    write_entry(resolve_output_path(), line)


if __name__ == "__main__":
    main()
