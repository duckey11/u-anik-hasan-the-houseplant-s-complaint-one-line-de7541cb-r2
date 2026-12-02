"""Write the houseplant's one-line complaint to /output/entry.txt.

The plant, a week without water, has begun eating its own lower
leaves for moisture and sends a dignified farewell, saying goodbye
to the fern beside it. Flat, dry, dignified, dark but funny.
"""

import os

ENTRY = (
    "I ate my lower leaves for moisture, said goodbye to the fern, "
    "and left a gentleman, not a beggar."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
