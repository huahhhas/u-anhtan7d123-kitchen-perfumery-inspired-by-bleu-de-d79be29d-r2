import os

ENTRY = """Kitchen Bleu (inspired-by, 50g bottle)
Top: lemon oil 1.4g, grapefruit oil 0.7g, mint oil 0.3g.
Heart: ginger oil 0.9g, grapefruit oil 0.5g.
Base: cedarwood oil 1.6g, sandalwood oil 1.4g, incense oil 0.7g.
Oils total 7.5g; add perfumer's alcohol 42.5g (50g total, 15%).
Mix: weigh on a 0.1g scale into a clean glass bottle: base first, then ginger and heart grapefruit, then lemon, top grapefruit and mint last. Add alcohol slowly, cap, swirl 30 seconds.
Macerate: label the date; store dark and cool 14 days, shake once daily the first week, then rest 2 days. Keep capped, away from heat and flame.
Patch test: dab a pea-size drop on the inner forearm, wait 24 hours, and do not use if red, itchy or sore; avoid eyes and broken skin.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
