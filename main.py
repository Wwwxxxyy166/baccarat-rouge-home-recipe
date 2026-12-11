import os

ENTRY = "Inspired-by home Baccarat Rouge 540, 10 ml at 20%: concentrate 2 ml - saffron tincture 0.10 ml, jasmine absolute 0.25 ml, hedione 0.40 ml, amberwood (Iso E Super type) 0.60 ml, ambroxan 0.35 g, ethyl maltol crystals 0.08 g for the sugar-cane sweetness, fir balsam absolute 0.07 ml, cedarwood oil 0.15 ml, oakmoss absolute 0.03 ml, ambergris accord 0.05 ml. Warm 3 ml perfumer's alcohol (96% ethanol), dissolve the ambroxan and ethyl maltol fully, then add amberwood, hedione, cedar, fir, oakmoss, ambergris accord, jasmine, and the saffron last. Seal and macerate 4 weeks dark, swirling weekly; top to 10 ml with ethanol for a 20% extrait and rest 1 more week. Wear one spray on chest or wrist and never rub; the saffron-jasmine opening needs ten minutes before the amber-sugar base blooms, and it lasts 8+ hours, so start light. Patch test first, keep from flame, ventilate while mixing, store dark and upright. An original home blend from public notes, not the commercial formula."

MAX_CHARS = 1000


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry is {len(text)} chars, limit is {MAX_CHARS}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
