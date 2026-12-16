import os

LINES = [
    "Kitchen Candle: Inspired-by Mahogany Teakwood (original blend)",
    "From public notes only - rich mahogany, black teakwood, dark oak, frosted lavender - not the proprietary formula.",
    "Makes one 220 ml jar, about 75 mm wide; total fill 187 g.",
    "Weigh 170 g soy wax flakes. Fragrance oils 17 g (10% of wax): mahogany 6 g, black teakwood 5 g, dark oak 4 g, frosted lavender 2 g.",
    "Wick: ECO 10 cotton wick, fixed dead-center with a glue dot.",
    "1. Warm the empty jar in warm water so wax sticks cleanly, dry it well, press in the wick.",
    "2. Melt wax in a double boiler; check with a thermometer, heat to 75C.",
    "3. Off heat, cool to 60C, add all fragrance, stir slowly for 2 minutes.",
    "4. At 55C pour slowly down the jar side to 10 mm below the rim; tap out bubbles, hold wick centered with chopsticks.",
    "5. Set undisturbed 24 hours, lid on, then cure 14 days before first burn.",
    "Safety: trim wick to 5 mm before every burn and never leave the lit candle unattended.",
]


def main():
    entry = chr(10).join(LINES)
    assert 1 <= len(entry) <= 1000
    assert 1 <= len(entry.encode("utf-8")) <= 1000
    assert entry.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(len(entry), len(entry.encode("utf-8")))


if __name__ == "__main__":
    main()
