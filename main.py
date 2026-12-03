# SPDX-License-Identifier: MIT
import os

ENTRY = """Terasi & Salted-Yolk Golden Fried Rice (2)
400g cold cooked rice. Sauce: 1 tbsp kecap manis, 2 tsp light soy, 1 tsp fish sauce, 1/2 tsp sugar, 1/4 tsp white pepper. Protein: 120g diced chicken thigh, 30g anchovies. Veg: 80g cabbage, 60g carrot, 40g peas. Egg: 2 beaten, 1 mashed salted yolk. Aromatics: 3 shallots, 3 garlic, 2 chillies, 1 tsp toasted terasi, 3 spring onions, lime.
1) High heat, 2 tbsp oil: anchovies 1 min, crisp; lift out. 2) Chicken 3 min, browned; push aside, scramble egg 30 sec. 3) Medium-high: shallot, garlic, chilli, terasi 45 sec, fragrant. 4) Highest heat: rice + yolk, toss 2 min, break clumps; veg 1 min. 5) Sauce round wok edge to caramelise, toss 90 sec; anchovies, spring onion, lime juice in.
Variations: A) 150g prawns for chicken, 90 sec. B) Veggie: 150g tofu, 80g mushrooms; soy for fish sauce/terasi.
Tips: 1) Day-old dry rice, grains apart. 2) Screaming-hot wok, small batch, sauce on edge: smoky, not steamed. 3) Dry veg, little sauce last; toss, don't mash.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
