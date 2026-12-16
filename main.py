import os

ENTRY = (
    "I sent $96 apology roses to Maya, your ex. Her husband signed at "
    "2:04 a.m., read the card aloud, and kept it. You're their dinner "
    "story now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 179, "entry gate check failed"


if __name__ == "__main__":
    main()
