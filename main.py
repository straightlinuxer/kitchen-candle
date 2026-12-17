from pathlib import Path

ENTRY = """Mahogany Teakwood — Inspired Candle (one 220 g pour)

200 g soy wax
Fragrance blend, 10% load (20 g total):
- 8 g mahogany fragrance oil
- 6 g black teakwood fragrance oil
- 4 g dark oak fragrance oil
- 2 g frosted lavender fragrance oil
1 wick (CD 18 or ECO 12), centered in a 220 g jar

1. Melt the wax in a double boiler to 85 C.
2. At 70 C, stir in the four oils for 2 minutes.
3. Let it cool to 60 C and pour into the warmed jar, wick centered.
4. Cure 7 days before the first burn.

The blend is the original: woods forward, with the frosted lavender a whisper on top.

Safety: trim the wick to 5 mm before each burn, never burn longer than 4 hours, and stop when 10 g of wax remains."""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
