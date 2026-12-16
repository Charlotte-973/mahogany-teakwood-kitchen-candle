import os as _os

_LINES = [
    "Mahogany Teakwood-Inspired Kitchen Candle",
    "My original blend from Bath & Body Works' public notes, not its formula.",
    "One candle, a 75mm-wide 240ml jar.",
    "You need: 170g soy wax; 17g fragrance oils (10% load): 6g rich mahogany, 5g black teakwood, 4g dark oak, 2g frosted lavender; one pre-tabbed CD-12 cotton wick. The 187g total fills it with headroom.",
    "1. Stick the wick dead-centre on a wick sticker.",
    "2. Melt wax in a jug over simmering water, never direct heat, to 82°C; take off heat.",
    "3. Cool to 65°C, add the oils, and stir slowly 2 minutes, scraping the sides, so it binds without cooking off the lavender.",
    "4. Cool to 57°C, pour slowly down the jar wall, centre the wick with a chopstick across the rim, leave undisturbed 24 hours.",
    "5. Lid and cure 14 days; soy needs the wait for a full scent throw.",
    "Woods lead, oak keeps it dry, frosted lavender lifts coolly, never floral.",
    "Safety: trim the wick to 5mm before each burn, burn 4 hours maximum, and never leave it lit unattended.",
]


def _render_recipe():
    """Join the recipe lines into the entry text, newline-terminated."""
    return "\n".join(_LINES) + "\n"


def main():
    target_dir = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _os.makedirs(target_dir, exist_ok=True)
    target = _os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(_render_recipe())
    _os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
