from card_common import Card, R

card = Card("twice-cooked-pork", "Twice-cooked pork",
            "Boiled then stir-fried belly with doubanjiang, leek and green pepper. Scaled for 1, 2, 3 or 4",
            prep="10 min + 20-25 min simmer, 30 min chill", cook="8 min (3-4 people: about 14 min, two batches)",
            pan="Saucepan (simmer), blue steel wok (fry)")

card.section("Simmer (cover with cold water)", [
    R("Pork belly, skin-off, in one piece", 300, "g"),
    R("Ginger, 3 slices", 15, "g"),
    R("Spring onions, halved", 2, "x"),
])
card.section("Stir-fry", [
    R("Leek, white and pale green, sliced on the diagonal", 150, "g"),
    R("Green pepper, 2 cm pieces", 150, "g"),
    R("Garlic cloves, sliced", 2, "x"),
    R("Neutral oil", 1, "tsp", note="belly renders its own fat"),
])
card.section("Paste and seasoning", [
    R("Chuan Lao Hui doubanjiang", 1, "tbsp", note="stir the jar first"),
    R("Master sweet bean sauce", 1, "tsp"),
    R("Light soy (Kimlan)", 1, "tsp", note="optional, taste first"),
    R("Sugar", 1, "x", q1="pinch", q2="pinch", q3="pinch", q4="1/4 tsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 2, "tsp"),
])
card.method([
    ("Simmer", "Put the pork, ginger and spring onion in a pan, cover with cold water, bring to a boil, then simmer gently 20-25 min until just cooked."),
    ("Cool and slice", "Lift out, cool completely, chill 30 min. Cut 3 mm slices that do not tear."),
    ("Render", "Heat the wok on medium-high with the oil. Fry the slices in one layer 3-4 min until the edges curl and the fat turns translucent. 3 or 4 people: two batches. Push the pork aside and spoon off all but about 1 tbsp fat."),
    ("Paste", "Stir the jar of doubanjiang, then fry it in the clear space 20-30 s until the oil turns red. Add the sweet bean sauce for 10 s and toss with the pork."),
    ("Veg", "Add garlic, then leek and green pepper. Stir-fry 1-2 min on high until the leek softens but the pepper keeps a bite."),
    ("Season", "Add the sugar and Shaoxing, toss 20 s. Taste. Add light soy only if it needs it. Serve at once."),
])
card.callout("Wok and heat notes", [
    "The doubanjiang is very salty. Add no salt and taste before any soy.",
    "Use little cooking oil. The belly renders plenty and the paste adds red oil. Keep the paste moving: it scorches in seconds and goes bitter.",
    "Slice the pork cold. Warm belly smears.",
    "Blue steel care: after fermented or salty sauces, rinse with hot water immediately, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["Chuan Lao Hui doubanjiang", "Master sweet bean sauce", "Kimlan light soy", "Yutaka or Taijade Shaoxing wine"],
    tesco=["pork belly, skin-off", "leek", "green pepper", "ginger", "spring onions", "garlic", "sugar", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
