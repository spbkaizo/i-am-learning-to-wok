from card_common import Card, R

card = Card("mapo-tofu", "Mapo tofu",
            "Tofu in a numbing, spicy bean sauce, built on LKK Ma Po sauce. Scaled for 1, 2, 3 or 4",
            prep="10 min", cook="15 min (3-4 people: about 20 min)", pan="Blue steel wok")

card.section("Base", [
    R("LKK Spicy Bean Ma Po sauce", 3, "tbsp", note="check the jar's serving guide"),
    R("Soft or firm tofu, 2 cm cubes", (300, 400), "g"),
    R("Minced pork or beef", 150, "g"),
    R("Water or stock", 150, "ml"),
], note="3 tbsp per 2 people is a start")
card.section("Aromatics and extras", [
    R("Garlic cloves, minced", 2, "x"),
    R("Ginger, minced", 10, "g"),
    R("Chuan Lao Hui doubanjiang (optional)", 1, "tbsp", note="stir the jar first"),
    R("Neutral oil", 2, "tbsp"),
    R("Sichuan peppercorns (Easia), whole", 1, "tsp"),
    R("Spring onions, thin rings", 2, "x"),
])
card.section("Thickener and seasoning", [
    R("Potato starch (CY)", 2, "tsp"),
    R("Cold water, for the slurry", 2, "tbsp"),
    R("Light soy (Kimlan), only if needed", 1, "tsp", note="taste first"),
    R("MSG (Lotus), only if flat", 0.25, "tsp", q3="1/4 tsp"),
])
card.method([
    ("Toast the pepper", "Dry-fry the peppercorns in a small pan on low 1-2 min until fragrant. Grind coarse and keep for the end."),
    ("Blanch the tofu", "Simmer the cubes in 1 L water with 1 tsp salt for 2 min. Drain gently. It firms up and stops breaking."),
    ("Brown the mince", "Heat the wok on medium-high, add the oil and mince. Press and stir 3-4 min until the water cooks off and the edges crisp. 3 or 4 people: two batches."),
    ("Fry the paste", "Optional: push the mince aside, fry the doubanjiang 20-30 s until the oil turns red. Add garlic and ginger for 15 s."),
    ("Sauce", "Add the Ma Po sauce and water, bring to a simmer, stirring, 1 min."),
    ("Simmer the tofu", "Slide in the tofu. Simmer on medium-low 4-5 min. Push with the back of a ladle rather than stirring."),
    ("Thicken", "Mix starch and cold water. Stir in three additions, 20 s apart, until the sauce clings."),
    ("Taste and finish", "Taste. Add light soy only if it needs salt, and a pinch of MSG if flat. Stir in half the spring onion. Plate, then scatter ground Sichuan pepper and the rest of the onion."),
])
card.callout("Wok and heat notes", [
    "The sauce is pre-seasoned with no MSG added. Taste before adding soy, and doubanjiang is salty too.",
    "Add the Sichuan pepper at the end. Cooked long it turns bitter and the numbing fades. Keep the simmer gentle so the tofu stays whole.",
    "Blue steel care: salty, fermented chilli sauces attack the seasoning. Rinse with hot water immediately, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["LKK Spicy Bean Ma Po sauce 340 g", "Chuan Lao Hui doubanjiang (optional)", "Easia Sichuan peppercorns",
         "CY potato starch", "Kimlan light soy", "Lotus MSG"],
    tesco=["soft or firm tofu", "minced pork or beef", "garlic", "ginger", "spring onions", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
