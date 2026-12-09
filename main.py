"""One line that has to carry the whole cat.

Candidates drafted before choosing:
1. A tabby with one white paw who dragged a fried fish under the bed.
2. A black shadow who ignores her bed for the rice-cooker box.
3. A scar-eared street king trading dead geckos for breakfast.
4. The winner: an orange landlord with a 4:12 a.m. tap ritual, a
   sommelier's sip, and a claim on the clean laundry. The exact time
   and the weight are the details no generic cat line would invent.
"""

CAT_LINE = (
    "Mochi, a 6kg orange landlord, screams at 4:12 a.m. for the bathroom "
    "tap, sips twice like a disappointed sommelier, then sleeps on my "
    "clean laundry."
)

LIMIT = 200  # gate: entry.txt must be 1..200 characters


def emit(text):
    """Write the line to the harness output directory."""
    import os
    from pathlib import Path

    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_text(text, encoding="utf-8")
    return path / "entry.txt"


if __name__ == "__main__":
    line = " ".join(CAT_LINE.split())
    if not 1 <= len(line) <= LIMIT:
        raise SystemExit(f"line is {len(line)} chars, gate is 1..{LIMIT}")
    print(emit(line), len(line))
