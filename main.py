"""One Instant Noodle Pack, One Genius Upgrade.

make.fun bounty: u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993

The entry is a program (main.py) that writes ONE mouth-watering plain-text
sentence to /output/entry.txt: the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl (max 180 chars).

The upgrade: toast the dry noodle block itself. The field is crowded with
jammy eggs, miso butter and chilli crisp -- all of them enrich the broth the
same way. Toasting changes the noodles instead: the block blisters and
crackles in sesame oil, then simmers in the broth, so every strand comes out
nutty, smoky and shatteringly crisp at the edges. One move, one packet, no
extra shopping beyond a pantry bottle of sesame oil.
"""

import os

# The entry: one sentence, 164 characters, plain text, no trailing newline.
ENTRY = (
    "Toast the dry noodle block in sesame oil until its edges blister "
    "and crackle, then simmer it in the broth so every strand turns "
    "nutty, smoky and shatteringly crisp."
)


def main() -> None:
    # Gate self-check: the scorer only judges UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly here, never silently
    # hand in an invalid entry.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1 to 180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
