from card_common import Card, R

card = Card("red-braised-chicken-thighs", "Red-braised chicken thighs",
            "Hong shao ji: bone-in thighs braised in soy, wine and rock sugar. Scaled for 1, 2, 3 or 4",
            prep="10 min", cook="45-50 min", pan="Cast iron pan or lidded saucepan (not the wok)")

card.section("Chicken", [
    R("Chicken thighs, bone-in, skin-on", (500, 600), "g"),
    R("Neutral oil", 1, "tbsp"),
])
card.section("Aromatics", [
    R("Star anise (Easia)", 2, "x", q1="1", q2="2", q3="2", q4="3"),
    R("Cinnamon stick", 1, "x", q1="1/2", q2="1", q3="1", q4="1"),
    R("Ginger, sliced", 20, "g"),
    R("Garlic cloves, smashed", 4, "x"),
    R("Spring onions, 5 cm lengths", 2, "x"),
])
card.section("Braising liquid", [
    R("Yellow rock sugar, crushed to pea-size", (15, 20), "g", q3="25-30 g"),
    R("Shaoxing wine (Yutaka or Taijade)", 3, "tbsp"),
    R("Light soy (Kimlan)", 2, "tbsp"),
    R("Dark soy (Kimlan)", 1, "tbsp"),
    R("Water, to nearly cover", 250, "ml", note="thighs about 3/4 submerged"),
])
card.method([
    ("Sear", "Pat the thighs dry. Heat the oil in the cast iron pan on medium-high. Sear skin-side down 5-6 min until golden, flip 2 min. Pour off all but 1 tbsp fat. 3 or 4 people: sear in two batches."),
    ("Aromatics and deglaze", "Add ginger, garlic, spring onion, star anise and cinnamon, stir 30-60 s. Add the Shaoxing and boil 30 s, scraping up the browned bits."),
    ("Method A: simmer then reduce", "Add both soys, the rock sugar and water. Bring to a boil, cover, simmer on low 20-25 min, turning once. Uncover, raise to medium-high and reduce 8-10 min, spooning sauce over, until glossy and coating a spoon."),
    ("Method B: caramelise first", "Before the chicken goes in, heat the crushed sugar in the oil on low 3-4 min, swirling, until amber, not dark brown. Add the seared thighs and turn 1-2 min. Add the Shaoxing, soys, aromatics and boiling water (it spits, so stand back). Cover and simmer 20-25 min, then reduce uncovered as in A."),
    ("Check and rest", "The thickest thigh should reach 85 °C or more and pull from the bone. Rest 5 min. Serve with rice and greens."),
])
card.callout("Wok and heat notes", [
    "Rock sugar never goes into a cold sauce, where it will not dissolve evenly. Melt it with the hot liquid, or caramelise it in oil first.",
    "Caramel goes from amber to burnt in seconds, so pull the pan off the heat at amber. Add liquid hot, never cold, or it seizes.",
    "Use the cast iron pan or a lidded saucepan. Keep the blue steel wok out of a 45 min wet braise. After it, wash the cast iron, dry over the heat and wipe with a thin film of oil.",
    "If the blue steel wok ever meets an acidic or curry sauce: rinse with hot water immediately, dry over the heat, wipe with oil.",
])
card.shopping(
    chi=["yellow rock sugar", "Easia star anise and cinnamon stick", "Yutaka or Taijade Shaoxing wine",
         "Kimlan light and dark soy"],
    tesco=["bone-in chicken thighs, skin-on", "ginger", "garlic", "spring onions", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
