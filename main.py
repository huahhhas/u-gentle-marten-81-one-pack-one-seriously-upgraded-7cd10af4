"""One Pack, One Seriously Upgraded Bowl.

Writes a complete one-pack instant noodle upgrade recipe to
/output/entry.txt (1-1000 UTF-8 chars, the gate for this bounty).
Pure stdlib, deterministic, no network, no secrets.
"""
import os

RECIPE = (
    "ONE-PACK MISO-PEANUT NOODLE BOWL - 1 pack chicken instant noodles, "
    "400ml water. Broth boost: 1 tsp white miso, 1 tsp smooth peanut butter, "
    "1/2 tsp grated fresh ginger, 1 tsp chilli crisp, 1 tsp lime juice. Protein: 1 egg + 4 slices (40g) "
    "smoked ham, torn. Veg: 60g frozen peas, 2 spring onions sliced. "
    "Toppings: 1 tsp sesame seeds, extra chilli crisp. "
    "1) Boil 400ml water on high. "
    "2) Add noodles + seasoning sachet, cook 2 min. "
    "3) Stir in peas and ham, cook 1 min. "
    "4) Off the heat, whisk in miso, peanut butter, ginger and lime. "
    "5) Crack the egg in, lid on, rest 2 min - yolk stays runny and enriches the broth. "
    "6) Top with spring onions, sesame and chilli crisp. Eat at once. "
    "Variations: swap ham for 60g tinned tuna; swap lime for 1 tsp rice "
    "vinegar + a pinch of sugar. "
    "Tips: never boil miso - it turns dull. Keep water at 400ml so the broth "
    "stays rich. Serve fast; noodles go soggy after 5 min."
)

def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {out}")

if __name__ == "__main__":
    main()
