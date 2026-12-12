"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: leave the laundry on the chair long enough and it becomes "
    "furniture, then a roommate who also owes you rent."
)


def output_path():
    """Return the grader output path, with a local fallback for testing."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        return os.path.join(output_dir, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def verify(path):
    """Read the tip back and enforce the one-sentence, 25-word gate."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read().strip()
    words = text.split()
    if text != TIP:
        raise ValueError("entry.txt does not hold the intended tip")
    if not 1 <= len(text) <= 160:
        raise ValueError("tip must be 1 to 160 characters")
    if len(words) > 25:
        raise ValueError("tip must be at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("tip must be a single sentence")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")
    os.chmod(path, 0o644)
    verify(path)


if __name__ == "__main__":
    main()
