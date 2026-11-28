from card_common import Card, R

card = Card("salt-and-pepper-chicken", "Salt and pepper chicken",
            "Double-fried potato-starch crust tossed with garlic and chilli. Scaled for 1, 2, 3 or 4",
            prep="20 min + 15-20 min marinade", cook="20 min (3-4 people: about 30 min, fry in batches)",
            pan="Deep saucepan (fry), blue steel wok (toss)")

card.section("Marinade (15-20 min, then pat dry)", [
    R("Chicken thigh, boneless, bite-size", 450, "g"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 1, "tbsp"),
    R("White pepper (Easia)", 0.5, "tsp"),
    R("Garlic clove, crushed", 1, "x", q1="1", q2="1", q3="2", q4="2"),
    R("Salt", 0.25, "tsp", q3="1/4 tsp"),
])
card.section("Coating and frying oil", [
    R("Potato starch (CY)", 120, "g"),
    R("Egg white", 1, "x", q1="1/2 (15 g)", q2="1 (30 g)", q3="1 1/2 (45 g)", q4="2 (60 g)"),
    R("Neutral oil for frying, about 2 cm deep", 500, "ml", q1="400 ml", q2="500 ml", q3="550 ml", q4="600 ml"),
])
card.section("Seasoning and toss", [
    R("White pepper (Easia)", 1, "tsp"),
    R("Five spice (Easia)", 0.25, "tsp", q3="1/4 tsp"),
    R("MSG (Lotus)", 0.25, "tsp", q3="1/4 tsp"),
    R("Salt", 0.5, "tsp"),
    R("Garlic cloves, minced", 2, "x"),
    R("Red chillies, finely sliced", (1, 2), "x", q1="1", q2="1-2", q3="2-3", q4="2-4"),
    R("Spring onions, thin rings", 2, "x"),
    R("Neutral oil for the toss", 1, "tbsp"),
])
card.method([
    ("Coat", "Marinate 15-20 min and pat dry. Coat in the egg white, then roll in the starch and press firmly. Rest on a rack 5 min."),
    ("First fry, 160 °C", "Heat the oil in a deep saucepan to 160 °C (probe thermometer). Fry in small uncrowded batches 3-4 min until pale gold. Lift onto a rack."),
    ("Rest", "Rest 5 min so the crust sets. For 3 or 4 people finish every first fry before starting the second."),
    ("Second fry, 190 °C", "Raise the oil to 190 °C and fry again 60-90 s until deep golden. Drain on a rack, not kitchen paper."),
    ("Toss", "Mix the pepper, five spice, MSG and salt. Heat the wok until smoking, add the oil, then garlic, chilli and half the spring onion for 20-30 s."),
    ("Season", "Add the chicken and seasoning, toss 30-45 s. Add the rest of the spring onion. For 3 or 4 people toss in two batches. Serve at once."),
])
card.callout("Wok and heat notes", [
    "Keep the oil at temperature. Under 150 °C the crust soaks oil, over 200 °C it burns before the centre cooks. Let it recover between batches.",
    "Hot oil: never leave the pan, keep a lid beside it, never put water on an oil fire. Cool fully, then strain.",
    "Toss only when the chicken is ready. The crust softens within minutes.",
    "Blue steel care: wipe out the wok, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["CY potato starch", "Kimlan light soy", "Yutaka or Taijade Shaoxing wine", "Easia white pepper",
         "Easia five spice", "Lotus MSG"],
    tesco=["chicken thighs", "eggs", "garlic", "red chillies", "spring onions", "neutral oil (about 600 ml)", "salt"])

if __name__ == "__main__":
    print(card.build())
