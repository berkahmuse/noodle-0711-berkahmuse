"""Peanut-lime broth, berkahmuse.

Pantry satay logic: peanut butter melts into the hot seasoning
broth, lime cuts the richness, chili wakes it up, and the sauce
clings instead of pooling at the bottom of the bowl.
"""

import os

SENTENCE = (
    "Whisk a spoonful of peanut butter, lime juice and chili into "
    "the steaming broth until every strand wears a glossy satay "
    "coat, creamy first, then tangy, then quietly fiery."
)


def check_gate(text):
    """One sentence, one line, inside the 1-180 character gate."""
    if not 1 <= len(text) <= 180:
        return False
    if "\n" in text or text != text.strip():
        return False
    return text.endswith(".") and text.count(".") == 1


def main():
    assert check_gate(SENTENCE), len(SENTENCE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
