from card_common import Card, R

card = Card("salt-and-pepper-chips", "Salt and pepper chips",
            "Frozen chips, baked then tossed in the wok with garlic, chilli and spice. Scaled for 1, 2, 3 or 4",
            prep="5 min", cook="25-30 min (mostly baking)",
            pan="Oven tray or air fryer, blue steel wok (toss)")

card.section("Chips", [
    R("Frozen thin straight-cut fries (no crinkle-cut, no batter)", 450, "g", q1="225 g", q2="450 g", q3="675 g", q4="900 g"),
])
card.section("Seasoning (mix in a small bowl)", [
    R("Salt", 1, "tsp"),
    R("White pepper (Easia)", 0.5, "tsp"),
    R("Five spice (Easia)", 0.5, "tsp"),
    R("MSG (Lotus)", 0.25, "tsp", q3="1/2 tsp"),
    R("Sugar", 0.5, "tsp"),
])
card.section("Aromatics and toss", [
    R("Neutral oil", 1, "tbsp"),
    R("Garlic cloves, finely chopped", 2, "x"),
    R("Spring onions, sliced", 2, "x"),
    R("Red chilli, sliced", 1, "x", q1="1/2", q2="1", q3="1-2", q4="2"),
    R("Ginger, finely chopped", 10, "g", q1="5 g"),
])
card.method([
    ("Cook the chips", "Bake or air-fry from frozen for the pack time plus 3-4 min, shaking or turning halfway, until crisp. Do not crowd the tray: 3 or 4 people need two trays or two air-fryer batches."),
    ("Aromatics", "Heat the wok until smoking, add the oil, then garlic, ginger, chilli and half the spring onion. Stir 20-30 s until fragrant, not browned."),
    ("Toss", "Add the hot chips and the seasoning. Toss 30-40 s, add the rest of the spring onion and serve at once. For 3 or 4 people toss in two batches."),
])
card.callout("Upgrade: from scratch (600 g potato per 2 people, fry in batches of 300 g)", [
    "Cut floury potatoes (Maris Piper) into 1 cm batons. Soak 30 min in cold water, drain, dry very thoroughly on a tea towel, then toss with 1 tbsp potato starch per 600 g.",
    "First fry at 160 °C for 5-6 min until cooked but pale. Drain on a rack, rest 10 min. Second fry at 190 °C for 3-4 min until golden. Then use the method above.",
    "Use a probe or oil thermometer, about 800 ml oil, wok no more than half full. Never leave hot oil, keep a lid nearby (never water), lower chips in gently, cool the oil fully before moving it.",
])
card.callout("Tips and wok care", [
    "Buy thin straight-cut fries. Crinkle-cut and battered fries go soft and carry the seasoning badly.",
    "Dry chips are the whole trick for the from-scratch version. Do not skip the drying.",
    "Blue steel care: wipe out the wok, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["Easia white pepper", "Easia five spice", "Lotus MSG"],
    tesco=["frozen thin fries", "garlic", "spring onions", "red chilli", "ginger", "neutral oil", "sugar, salt"])

if __name__ == "__main__":
    print(card.build())
