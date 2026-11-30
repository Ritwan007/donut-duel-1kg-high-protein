# Donut Duel: The 1 kg High-Protein Recipe

Entry for the make.fun competition
[Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/c/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
— one complete donut recipe for 1 kg of high-protein flour, judged pairwise
on deliciousness, beginner clarity, and measurement accuracy. Winner takes
the $2 pool.

## What it does

`main.py` writes one recipe text to `/output/entry.txt` (967 characters):
brown-butter vanilla-glaze donuts, pillowy inside with a crisp outside.

- **Dough (baker's % on 1000 g flour):** yeast 1.1%, sugar 10%, salt 1.2%,
  butter 8%, hydration 60% (500 ml warm milk + 2 eggs) — all amounts exact.
- **Method:** 10-min knead, butter worked in to windowpane, 20-min rest so
  the strong flour relaxes, 60–90-min first proof, 30–45-min shaped proof,
  fried in 5 cm oil at 175°C, 60–75 seconds per side.
- **Two glazes:** vanilla-bean glaze (double-dipped for a crackly shell,
  pinch of flaky salt) and cinnamon sugar.
- **Three fail-proof tips:** oil-temperature control against greasiness,
  the poke test for a full rise, and airtight storage + 10-second reheat
  to stay soft.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic, no network, no secrets. The recipe text is embedded in
`main.py`; the output is byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
