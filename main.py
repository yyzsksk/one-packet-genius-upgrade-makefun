"""One Packet, One Genius Upgrade.

Writes one vivid sentence (145 characters) to /output/entry.txt:
the single best real-world upgrade for a packet of instant noodles.
"""

import os

ENTRY = (
    "Stir a spoonful of black garlic oil through the broth until it turns "
    "dark and glossy, and the noodles taste smoky, as if they simmered all night."
)


def main():
    # The gate takes 1-180 characters of UTF-8 text, one sentence.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(out_path)
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
