"""Saigon garlic-butter crab fried rice — make.fun entry program.

Prints the recipe and writes it to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output) for the harness gate.
"""

import os

ENTRY = """SAIGON GARLIC-BUTTER CRAB FRIED RICE
Rice: 2 cups cold day-old jasmine rice.
Sauce, mixed first: 1 tbsp fish sauce, 1 tsp sugar, juice of 1 lime, 1 tsp chilli flakes.
Protein: 200 g picked crab meat. Egg: 2, beaten. Veg: 100 g peas, 3 spring onions. Aromatics: 5 garlic cloves, 1 shallot, 1 tbsp ginger.
1. Melt 30 g butter on high heat, 1 min; fry half the garlic golden and crisp, scoop out.
2. Garlic, shallot, ginger in the butter, 30 sec; crab in, 1 min.
3. Rice in; press flat, leave 90 sec so the bottom crisps, toss 2 min.
4. Sauce round the wok edge; toss 1 min until every grain glistens.
5. Push aside; scramble the eggs 40 sec; fold in peas, spring onions, crisp garlic.
Variations: (a) Prawns: 200 g prawns for crab, 2 min. (b) Salted egg: 1 mashed yolk with the butter.
Tips: 1. Cold day-old rice only - warm rice steams and clumps. 2. Smoking-hot wok, one thin layer, never crowded - that's the smoky char. 3. Sauce round the edge, never on top - grains stay separate, never soggy."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    print(ENTRY)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
