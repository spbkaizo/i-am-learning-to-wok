from card_common import Card, R

card = Card("kung-pao-chicken", "Kung pao chicken",
            "Sweet, sour and numbing chicken with peanuts and dried chilli. Scaled for 1, 2, 3 or 4",
            prep="15 min + 15-20 min marinade", cook="8 min (3-4 people: about 14 min, two batches)",
            pan="Blue steel wok")

card.section("Marinade (15-20 min)", [
    R("Chicken thigh, boneless, 2 cm cubes", 400, "g"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 1, "tbsp"),
    R("Potato starch (CY)", 2, "tsp"),
    R("White pepper (Easia)", 0.25, "tsp", q3="1/4 tsp"),
])
card.section("Sauce (mix first)", [
    R("Chinkiang vinegar (H/Shun)", 2, "tbsp"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Dark soy (Kimlan)", 1, "tsp"),
    R("Sugar", 2, "tsp"),
    R("Shaoxing wine", 1, "tbsp"),
    R("Potato starch (CY)", 1, "tsp"),
    R("Water", 2, "tbsp"),
    R("Sesame oil (LKK)", 0.5, "tsp"),
])
card.section("Aromatics and finishing", [
    R("Dried chillies (Easia), snipped, seeds shaken out", (8, 10), "x", q1="4-5", q3="12-15"),
    R("Sichuan peppercorns (Easia)", 1, "tsp"),
    R("Garlic cloves, sliced", 3, "x", q1="2", q3="4"),
    R("Ginger, sliced thin", 15, "g", q3="25 g"),
    R("Spring onions: whites in 2 cm pieces, greens saved", 3, "x", q1="2", q3="4"),
    R("Roasted unsalted peanuts", 60, "g"),
    R("Neutral oil, total", 3, "tbsp"),
])
card.method([
    ("Prep", "Marinate the chicken 15-20 min. Mix the sauce, re-stir before pouring. Snip the chillies and shake out the seeds. Set everything beside the stove."),
    ("Sear the chicken", "Heat the wok until smoking, add a third of the oil and the chicken in one layer. Leave 45-60 s, then stir-fry 2-3 min until about 90% cooked. Tip out. 3 or 4 people: two batches."),
    ("Chillies and peppercorns", "Turn to medium heat, add the remaining oil, chillies and peppercorns for 15-20 s. Stop before they blacken or they turn bitter."),
    ("Aromatics", "Add garlic, ginger and spring onion whites for 15-20 s."),
    ("Sauce", "Turn to high, return the chicken, pour the sauce round the wok edge. Toss 30-45 s until glossy and clinging."),
    ("Finish", "Off the heat, add the peanuts and spring onion greens. Toss and serve at once."),
])
card.callout("Wok and heat notes", [
    "The peppercorns numb, they are not meant to be eaten. Push them aside on the plate.",
    "The dried chillies should darken slightly in the oil, never go black. Drop the heat or lift the wok off the burner if they colour too fast.",
    "Blue steel care: the sauce is acidic. Rinse the wok with hot water straight after, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["H/Shun Chinkiang vinegar", "Easia dried chillies and Sichuan peppercorns", "Kimlan light and dark soy",
         "Yutaka or Taijade Shaoxing wine", "CY potato starch", "Easia white pepper", "LKK sesame oil"],
    tesco=["chicken thighs", "roasted unsalted peanuts", "spring onions", "garlic", "ginger", "sugar", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
