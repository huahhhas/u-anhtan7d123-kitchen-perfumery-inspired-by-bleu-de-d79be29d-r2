"""Kitchen Bleu: inspired-by Bleu de Chanel DIY perfume recipe.

Writes one short recipe (grams, mixing, maceration, patch test)
to /output/entry.txt for the make.fun judge.
"""
import os

ENTRY = """Kitchen Bleu (inspired-by, 50g, ~15% oils)
Top: lemon oil 1.5g, grapefruit oil 0.8g, mint oil 0.25g.
Heart: ginger oil 0.85g, grapefruit oil 0.4g.
Base: cedarwood oil 1.7g, sandalwood oil 1.4g, incense oil 0.6g.
Oils 7.5g total; add perfumer's alcohol 42.5g = 50g.
Why: bright citrus-mint opens, warm ginger bridges, dry cedar + creamy sandalwood + a whisper of incense give the clean woody trail.
Mix: on a 0.1g scale in a clean glass bottle add base, then ginger and heart grapefruit, then top oils last. Pour alcohol in slowly, cap, swirl 30s.
Macerate: label date, keep dark/cool 14 days, shake daily week 1, rest 2 days; keep capped, away from heat/flame.
Patch test: one drop inner forearm, wait 24h; skip if red/itchy/sore, avoid eyes and broken skin."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
