"""Entry: the cat's excuse for knocking it over.

One line, at most 280 characters, written to entry.txt.
The cat is not sorry: it ran an inspection and the mug
failed. Bureaucratic calm, zero remorse: that is
the joke, and the 3:12 a.m. timestamp sells it.
"""
import os

TEXT = (
    "I didn't knock it off; I held a gravity audit at "
    "3:12 a.m., and your mug failed inspection."
)


def check_line(line):
    # Audit framing first, verdict last, no apology.
    assert "gravity audit" in line
    assert line.endswith("failed inspection.")
    assert "sorry" not in line.lower()
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 280, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
