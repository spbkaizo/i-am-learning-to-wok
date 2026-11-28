from card_common import Card, R

card = Card("chicken-fried-rice", "Chicken fried rice",
            "Wok-seared thigh, cold rice, egg and peas. Scaled for 1, 2, 3 or 4",
            prep="15 min + 15-30 min marinade. Cook the rice the day before",
            cook="10 min (3-4 people: about 18 min, two batches)",
            pan="Blue steel wok")

card.section("Rice (cook the day before)", [
    R("Long-grain rice, dry", 150, "g", note="400 g cooked at 2"),
    R("Water, 1:1.5 rice to water by volume", 285, "ml", note="150 g ~ 190 ml"),
])
card.section("Marinade (15-30 min)", [
    R("Chicken thigh, boneless, 1.5 cm dice", 400, "g"),
    R("Light soy (Kimlan)", 2, "tbsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 1, "tbsp"),
    R("Sesame oil (LKK)", 1, "tsp"),
    R("Garlic cloves, crushed", 2, "x"),
    R("Potato starch (CY)", 1, "tsp"),
])
card.section("Stir-fry", [
    R("Cold cooked rice", 400, "g"),
    R("Eggs, beaten", 2, "x"),
    R("Spring onions, whites/greens apart", 3, "x", q1="2", q3="4"),
    R("Garlic clove, minced", 1, "x", q1="1", q2="1", q3="2", q4="2"),
    R("Frozen peas", 80, "g"),
    R("Neutral oil, total", (2, 3), "tbsp"),
])
card.section("Seasoning", [
    R("Light soy (Kimlan)", (1, 2), "tbsp"),
    R("Dark soy (Kimlan)", 1, "tsp"),
    R("White pepper (Easia)", 0.25, "tsp", q3="1/4 tsp"),
    R("MSG (Lotus)", 0.25, "tsp", q3="1/4 tsp"),
    R("Sesame oil (LKK), to finish", 1, "tsp"),
])
card.method([
    ("Heat the wok", "Break the cold rice into loose grains with wet fingers and thaw the peas. No cast iron pre-heat: dry wok on full heat until it just smokes, 1-2 min. For 3 or 4 people cook two batches of about 2 portions."),
    ("Sear the chicken", "Add 1 tbsp oil. Spread the chicken in one layer, leave 60 s, then stir-fry 3-4 min until browned and cooked through. Tip out."),
    ("Scramble the egg", "Add 1/2 tbsp oil. Pour in the egg and stir 20-30 s until 80% set. Tip out with the chicken."),
    ("Aromatics and veg", "Add 1/2 tbsp oil, spring onion whites and garlic for 15 s, then the peas for 30 s."),
    ("Press the rice", "Add the rice and flatten it against the wok. Leave it untouched 30-45 s to dry and toast, then toss for 1 min, breaking up clumps."),
    ("Combine and season", "Return chicken and egg. Pour both soys down the side of the wok, add pepper and MSG, toss 1-2 min until every grain is coloured."),
    ("Finish", "Off the heat, add the sesame oil and spring onion greens. Toss 10 s and serve."),
])
card.callout("Wok and heat notes", [
    "Cold, dry rice is the whole dish: warm or same-day rice steams and clumps. Salt comes from the soy, so taste before adding more.",
    "Stay on full heat. If the wok cools and the rice sweats, stop stirring for 20 s to recover. A crowded wok stews the rice.",
    "Blue steel care: rinse with hot water immediately (no soap), dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["Kimlan light and dark soy", "Yutaka or Taijade Shaoxing wine", "LKK sesame oil", "CY potato starch",
         "Easia white pepper", "Lotus MSG", "long-grain rice"],
    tesco=["chicken thighs", "eggs", "spring onions", "garlic", "frozen peas", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
