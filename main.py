#!/usr/bin/env python3
"""Saigon Lemongrass Crab Fried Rice - make.fun entry.

Writes the recipe to entry.txt in the output directory and prints it.
"""

import os

ENTRY = """SAIGON LEMONGRASS CRAB FRIED RICE
Rice: 2 cups cold cooked jasmine rice. Fish-sauce caramel: 1 tbsp fish sauce, 1 tsp palm sugar, 1 tsp water. Finish: 1 lime.
200g crab meat; 2 eggs; ½ cup peas; 2 spring onions, sliced; 1 minced lemongrass core; 1 shallot, minced; 4 garlic cloves; 1 minced red chilli; 25g butter; 1 tbsp neutral oil.
1. Mix sauce. Heat oil over medium; fry sliced garlic 45 sec until golden; lift out.
2. Cook shallot, lemongrass, chilli in butter over medium-high 30 sec; add crab 30 sec.
3. Raise heat to high; add rice, spread thin, leave 60 sec; toss 90 sec. Add peas 45 sec. Push aside; scramble eggs 45 sec; fold in onions.
4. Pour sauce around edge; sizzle 20 sec; toss 30 sec. Off heat add lime juice/zest and crisp garlic.
Variations: swap in 200g prawns; cook 2 min; or add 1 mashed salted-egg yolk to butter.
Tips: 1. Cold, dry rice; separate clumps. 2. Single layer, hot wok; leave 60 sec for smoky crust. 3. Measure sauce; edge-sizzle; lime off heat—no soggy rice."""

def main():
    print(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
