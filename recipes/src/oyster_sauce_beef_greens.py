from card_common import Card, R

card = Card("oyster-sauce-beef-greens", "Oyster sauce beef and greens",
            "Sliced beef and crisp greens in a glossy sauce. Scaled for 1, 2, 3 or 4",
            prep="20 min + 15-20 min marinade", cook="10 min (3-4 people: about 16 min, beef in batches)",
            pan="Blue steel wok")

card.section("Beef marinade (15-20 min)", [
    R("Sirloin, rump or flank, 3 mm slices against the grain", 350, "g"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 1, "tbsp"),
    R("Potato starch (CY)", 1, "tsp"),
    R("Sesame oil (LKK)", 0.5, "tsp"),
    R("Water", 1, "tbsp"),
])
card.section("Sauce (re-stir before using)", [
    R("Oyster sauce (HBOY thick)", 2, "tbsp"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Dark soy (Kimlan)", 0.5, "tsp"),
    R("Shaoxing wine", 1, "tbsp"),
    R("White pepper (Easia)", 0.25, "tsp", q3="1/4 tsp"),
    R("Sugar", 0.5, "tsp"),
    R("Water or stock", 3, "tbsp"),
    R("Potato starch (CY)", 1, "tsp"),
])
card.section("Greens, aromatics and oil", [
    R("Pak choi, broccoli or tenderstem", (200, 250), "g", note="bite-size"),
    R("Garlic cloves, sliced", 2, "x"),
    R("Ginger, sliced thin", 15, "g", note="a thumb", q3="25 g"),
    R("Spring onions, 4 cm lengths", 2, "x"),
    R("Neutral oil, total", (2, 3), "tbsp"),
])
card.method([
    ("Prep", "Mix the beef with its marinade, starch last, and leave 15-20 min. Mix the sauce. For 3 or 4 people sear the beef in two batches of up to 350 g."),
    ("Blanch hard greens", "Broccoli or tenderstem only: boil 30-45 s, drain, shake dry. Pak choi goes in raw."),
    ("Sear the beef", "Heat the wok until smoking, add 1 tbsp oil and a batch of beef in one layer. Sear 30-45 s per side, tip out while still pink. Wipe the wok and repeat."),
    ("Aromatics", "Add 1 tbsp oil, then garlic, ginger and spring onion for 20-30 s, no browning."),
    ("Greens", "Add the greens and stir-fry 1-2 min on full heat. Add a splash of water if the wok is dry."),
    ("Return and sauce", "Return the beef with its juices. Re-stir the sauce and pour it round the wok edge. Toss 30-60 s until glossy. Serve with rice."),
])
card.callout("Wok and heat notes", [
    "Slice the beef while part-frozen (30 min in the freezer). Sear in batches, because crowded beef stews and goes grey. Keep the wok smoking between batches.",
    "Sauce goes in last. Its sugar and starch scorch on a dry wok. Oyster sauce is salty, so add no salt and taste before extra soy.",
    "Blue steel care: rinse with hot water immediately, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["HBOY thick oyster sauce", "Kimlan light and dark soy", "Yutaka or Taijade Shaoxing wine", "LKK sesame oil",
         "CY potato starch", "Easia white pepper"],
    tesco=["beef sirloin, rump or flank", "pak choi, broccoli or tenderstem", "garlic", "ginger", "spring onions",
           "sugar", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
