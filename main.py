import os

ENTRY = """Velvet Mocha-Vanilla Room Scent
Need: 500 ml water; 2 tbsp (12 g) coarsely ground coffee; 2 tsp vanilla extract; 1 tbsp dark brown sugar; 1 tsp cocoa powder; 2 strips orange peel, pith removed.
1. Toast coffee in a dry pan over medium heat for 60 seconds, stirring, until fragrant, not smoking.
2. Add water, sugar, cocoa and peel. Bring to a bare simmer, then cook uncovered on lowest heat for 20 minutes; never boil or let it dry out, topping up with hot water if needed.
3. Off heat, stir in vanilla, rest 5 minutes, then pour into a heatproof bowl for the room only — away from skin, pets and flames. Never leave simmering unattended; discard after use.
Scent: deep roasted coffee softened by creamy vanilla, dark cocoa and a bright whisper of orange, like a quiet luxury café at dusk."""

def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    for required in ("vanilla", "coffee", "500 ml", "room only"):
        assert required in ENTRY.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
