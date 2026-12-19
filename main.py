# Kitchen Libre: writes one DIY perfume recipe to entry.txt in
# the output directory. Original inspired-by blend from Libre's
# public notes only; 30.0 g bottle, 6.0 g scent + 24.0 g alcohol.
# Standard library only; no network.
import os

ENTRY = (
    "Kitchen Libre: original inspired-by perfume, not Libre's "
    "formula. One 30.0 g bottle, 20% scent; weigh scent oils "
    "on a 0.1 g scale.\n"
    "Top: lavender 0.6 g, mandarin 0.6 g, blackcurrant 0.3 g, "
    "petitgrain 0.3 g.\n"
    "Heart: lavender 0.5 g, orange blossom 0.6 g, jasmine 0.7 g.\n"
    "Base: white musk 0.9 g, vanilla 0.6 g, cedar 0.6 g, "
    "ambergris accord 0.3 g. Perfumer's alcohol 24.0 g.\n"
    "1. Tare a clean glass bottle; weigh in base, heart, then top, "
    "taring after each, fresh pipette per oil.\n"
    "2. Add alcohol, cap, shake 30 seconds until clear.\n"
    "3. Label and date; macerate 14 days in a dark cupboard, shake "
    "daily week one, rest 2 days, then decant to a spray bottle.\n"
    "Patch test: dab a drop inside your elbow, wait 24 hours; "
    "do not wear if it itches or reddens."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    # Gate-check the judged parts: every note, grams, steps, safety.
    for token in (
        "lavender", "mandarin", "blackcurrant", "petitgrain",
        "orange blossom", "jasmine", "musk", "vanilla", "cedar",
        "ambergris", "24.0 g", "30.0 g", "macerate 14 days",
        "Patch test", "24 hours",
    ):
        assert token in ENTRY, token
    # Scent subtotal must match the stated 20% of 30.0 g.
    scent = 0.6 + 0.6 + 0.3 + 0.3 + 0.5 + 0.6 + 0.7 + 0.9 + 0.6 + 0.6 + 0.3
    assert abs(scent - 6.0) < 1e-9, scent
    assert abs(scent + 24.0 - 30.0) < 1e-9
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
