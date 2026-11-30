"""Donut Duel entry: writes the 1 kg high-protein donut recipe to /output/entry.txt.

Recipe: Brown-Butter Vanilla Glaze donuts, pillowy inside, crisp outside.
Base dough (baker's % on 1000 g flour): yeast 1.1%, sugar 10%, salt 1.2%,
butter 8%, hydration 60% (500 ml milk + 2 eggs). Deterministic, no network,
no secrets: the text below is the whole entry.
"""

RECIPE = (
    "1kg High-Protein Donuts \u2014 Brown-Butter Vanilla Glaze, pillowy inside, crisp outside (makes 24)\n"
    "DOUGH: 1000g high-protein flour, 11g instant yeast, 100g sugar, 12g salt, 2 eggs (100g), 500ml warm milk (38C), 80g brown butter, cooled, 2 tsp vanilla.\n"
    "1 Mix flour, yeast, sugar, salt; add eggs, milk, vanilla. Knead 10 min.\n"
    "2 Add butter; knead 5 min to windowpane. Rest 20 min so strong flour relaxes.\n"
    "3 Proof 60-90 min till doubled.\n"
    "4 Roll 1.5cm thick, cut 8cm rings; proof 30-45 min till puffy.\n"
    "5 Fry in 5cm oil at 175C, 60-75 sec per side till golden; drain on a rack.\n"
    "GLAZES: (1) Vanilla bean: 200g icing sugar, 60ml milk, 1 tsp vanilla, seeds of 1 pod, pinch flaky salt \u2014 dip warm donuts twice for a crackly shell. (2) Cinnamon sugar: 150g sugar, 2 tsp cinnamon \u2014 toss warm.\n"
    "TIPS: 1 Oil under 170C makes greasy donuts \u2014 use a thermometer, fry 4 at a time. 2 Poke test: a slow spring-back means fully risen. 3 Store airtight; reheat 10 sec in microwave to stay soft.\n"
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
