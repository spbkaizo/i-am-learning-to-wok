from card_common import Card, R

card = Card("chow-mein", "Chow mein",
            "Egg noodles, chicken or beef and bean sprouts in a soy-oyster sauce. Scaled for 1, 2, 3 or 4",
            prep="15 min + 10 min marinade", cook="12 min (3-4 people: about 22 min, two batches)",
            pan="Blue steel wok")

card.section("Noodles", [
    R("Dried egg noodles", 200, "g", note="100 g per person"),
    R("Neutral oil, to toss the noodles", 1, "tbsp"),
])
card.section("Protein (10 min)", [
    R("Chicken thigh or beef, sliced thin", (200, 250), "g", note="100-125 g per person"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 1, "tsp"),
    R("Potato starch (CY)", 1, "tsp"),
])
card.section("Sauce", [
    R("Light soy (Kimlan)", 2, "tbsp"),
    R("Dark soy (Kimlan)", 2, "tsp"),
    R("Oyster sauce (HBOY thick)", 1, "tbsp"),
    R("Sesame oil (LKK)", 1, "tsp"),
    R("White pepper (Easia)", 0.25, "tsp", q3="1/4 tsp"),
    R("Sugar", 1, "x", q1="pinch", q2="pinch", q3="pinch", q4="1/4 tsp"),
    R("Shaoxing wine", 1, "tbsp"),
])
card.section("Stir-fry", [
    R("Bean sprouts", 200, "g"),
    R("Spring onions, 4 cm lengths", 3, "x", q1="2", q3="4"),
    R("Garlic cloves, sliced", 2, "x"),
    R("Neutral oil, total", 3, "tbsp"),
])
card.method([
    ("Prep", "Mix the sauce. Marinate the protein 10 min. For 3 or 4 people split everything into two batches (a 3-person card makes one 2-person and one 1-person batch)."),
    ("Cook the noodles", "Boil in plenty of water for 1 min less than the pack says. Drain, rinse cold, and shake dry for 2 min. Toss with the 1 tbsp oil. They must be dry."),
    ("Sear the protein", "Heat the wok until it just smokes. Add 1 tbsp oil, spread the protein in one layer, leave 45 s, then stir-fry 2-3 min. Tip out."),
    ("Aromatics and sprouts", "Add 1 tbsp oil. Stir garlic and spring onion 15 s, add the bean sprouts for 30 s and push aside."),
    ("Noodles", "Add the noodles, spread them out and leave 60-90 s so they catch. Toss, loosening strands with chopsticks."),
    ("Sauce and finish", "Return the protein, pour the sauce round the wok edge and toss 1-2 min until evenly brown. Serve at once. Keep batch one on a plate in a 100 °C oven while you cook batch two."),
])
card.callout("Noodle handling", [
    "Under-boil by 1 min. The noodles finish in the wok and stay springy. Rinse cold and drain thoroughly: wet noodles steam, clump and dilute the sauce.",
    "Do not stir constantly. Letting the noodles sit on the hot wok browns the edges. A wok full of noodles cannot get hot enough, so cook in batches.",
    "Blue steel care: soy and oyster sauce are salty. Rinse with hot water immediately, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["dried egg noodles", "Kimlan light and dark soy", "HBOY thick oyster sauce", "LKK sesame oil",
         "Yutaka or Taijade Shaoxing wine", "CY potato starch", "Easia white pepper"],
    tesco=["chicken thighs or beef", "bean sprouts", "spring onions", "garlic", "sugar", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
