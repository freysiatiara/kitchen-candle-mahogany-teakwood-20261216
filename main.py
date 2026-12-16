import os

ENTRY = """Mahogany Teakwood-inspired kitchen candle - my own blend from the public notes, not the proprietary formula
For one 240 ml jar, 75 mm across: 180 g soy container wax; 18 g fragrance (10% of the wax weight): rich mahogany 7 g, black teakwood 5 g, dark oak 4 g, frosted lavender 2 g. Wick: one pre-tabbed CD-14 cotton wick, 15 cm, about 2 g. Fill 198 g, below the rim.
1) Warm the clean, dry jar; stick the wick dead-centre and hold it upright with a clothespin across the rim. 2) Melt the wax in a jug in a water bath to 82°C; never let it boil. 3) Off the heat at 80°C, stir in the weighed fragrance slowly for 2 minutes - woods form the body, lavender only frosts the top. 4) At 57°C pour slowly down the wick, tap out bubbles, cool undisturbed 24 hours.
Cure 14 days, lid on, before the first burn: early on the lavender leads, then the mahogany and teakwood deepen.
Safety: trim the wick to 6 mm before every burn and never leave the lit candle unattended."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
