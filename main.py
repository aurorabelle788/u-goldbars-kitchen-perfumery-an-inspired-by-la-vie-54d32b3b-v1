import os

TEXT = """La Vie Est Belle-Inspired Kitchen Perfume (30 g, original)
Cosmetic-grade fragrance oils/absolutes per note, within supplier skin-use limits.
Top, juicy: blackcurrant 0.6 g, pear 0.8 g.
Heart, powdery floral: iris 0.7 g, jasmine 0.9 g, orange blossom 0.7 g.
Base, sweet/warm: praline accord 0.8 g, vanilla 0.7 g, patchouli 0.3 g, tonka bean 0.5 g.
Perfumer's alcohol 24.0 g. Scent 6.0 g + alcohol 24.0 g = 30.0 g (20%).
Mix: On a 0.1 g scale weigh base, heart, then top into a glass bottle; swirl 30 seconds. Add alcohol, cap, shake 1 minute.
Macerate: Capped, cool and dark, 3 weeks; shake 10 seconds daily in week 1, then rest. Spray-bottle it; label date + ingredients.
Patch test: Dab one drop inside your elbow, wait 24 hours; do not wear it if redness, itching, or burning appears."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
