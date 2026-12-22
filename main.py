"""One egg, one seriously upgraded breakfast, in a single line.

The one smart addition is chili crisp, used as the frying fat itself:
the egg cooks in its garlicky oil until the whites lace and shatter at
the edges while the yolk stays jammy, and the crunchy bits that were
the cooking medium become the topping. One spoon, one pan, no toast
required, and the contrast (crisp white, runny yolk, crunchy chili)
is what makes a plain egg feel like a finished dish.
"""

import os

LIMIT = 180

ENTRY = (
    "Fry the egg in a spoon of chili crisp until the whites lace and "
    "crisp, the yolk still jammy, then spoon the crunchy garlicky oil "
    "over it and eat straight from the pan."
)


def entry_destination():
    """Resolve where entry.txt goes: env var, /output, or cwd."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return os.path.join(configured, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def validate_entry(text):
    """Revision pass: one plain line, no padding, no links or hashtags."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no padding")
    if "#" in text or "http" in text:
        raise ValueError("plain text only: no hashtags or URLs")
    if len(text.split()) < 5:
        raise ValueError("entry is too short to describe a breakfast")
    if "egg" not in text:
        raise ValueError("the one egg must be in the entry")
    return text


def main():
    validate_entry(ENTRY)
    assert 1 <= len(ENTRY) < LIMIT, f"{len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY
    path = entry_destination()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
