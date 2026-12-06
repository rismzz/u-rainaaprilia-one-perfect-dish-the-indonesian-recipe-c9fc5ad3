#!/usr/bin/env python3
"""Rendang Daging Sapi Padang — one perfect Indonesian dish.

The recipe is embedded as a literal: deterministic, no randomness,
no network. The gate allows 1 to 1000 UTF-8 characters, so the text
is kept tight while still carrying exact amounts, timings, heat
levels and doneness cues — everything a first-time cook needs.

Why rendang: it is Indonesia's most famous dish for a reason. Beef
chuck simmers for hours in coconut milk and bumbu halus until the
sauce splits, darkens and clings to the meat in glossy, oily
ribbons. The cook knows it is done by sight and by spoon: the beef
shreds, the sauce is deep brown, the kitchen smells of chilli,
lemongrass and lime leaf. Served steaming over hot rice, it is the
plate that makes a reader want to cook tonight.
"""

import os

RECIPE = (
    "RENDANG DAGING SAPI — Padang, West Sumatra\n"
    "Slow-braised beef in spiced coconut milk, dark and\n"
    "spoon-tender. Serves 4; about 3 hours.\n"
    "\n"
    "BEEF & MILK\n"
    "500 g beef chuck, 5 cm cubes\n"
    "400 ml thick + 200 ml thin coconut milk\n"
    "2 lemongrass; 3 daun salam; 4 lime leaves\n"
    "5 cm galangal; 2 tbsp tamarind water\n"
    "1 tbsp palm sugar; 1 tsp salt\n"
    "\n"
    "BUMBU HALUS — blend smooth\n"
    "8 dried red chillies; 6 shallots; 4 garlic cloves\n"
    "3 cm ginger; 3 cm turmeric; 1 tsp coriander; 1/2 tsp cumin\n"
    "\n"
    "METHOD\n"
    "1. Blend bumbu with a splash of water until smooth.\n"
    "2. Simmer thick milk in a wok on medium heat, 10 min, until\n"
    "oil splits.\n"
    "3. Stir in bumbu, lemongrass, salam, lime leaves, galangal;\n"
    "fry 5 min until it smells of lime.\n"
    "4. Add beef, coat well, pour in thin milk; boil gently.\n"
    "5. Lowest heat; simmer uncovered 2.5 hours, stirring every\n"
    "15 min, until sauce is deep brown and clings to the meat\n"
    "in glossy ribbons.\n"
    "6. Stir in tamarind, palm sugar, salt; cook 10 min more.\n"
    "Serve over hot rice; beef shreds with a spoon."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
