from card_common import Card, R

card = Card("singapore-noodles", "Singapore noodles",
            "Curried rice vermicelli with chicken, egg ribbons and vegetables. Scaled for 1, 2, 3 or 4",
            prep="15 min + 10 min draining", cook="10 min (3-4 people: about 18 min, two batches)",
            pan="Blue steel wok")

card.section("Noodles", [
    R("Wet rice vermicelli (HDL)", 300, "g", note="dried: 120 g at 2 people, soak in hot, not boiling, water 5-8 min"),
])
card.section("Chicken (10 min)", [
    R("Chicken thigh, sliced thin", 200, "g"),
    R("Light soy (Kimlan)", 1, "tsp"),
    R("Shaoxing wine (Yutaka or Taijade)", 1, "tsp"),
    R("Potato starch (CY)", 1, "tsp"),
])
card.section("Sauce (mix first)", [
    R("Madras curry powder", 1, "tbsp"),
    R("Light soy (Kimlan)", 1, "tbsp"),
    R("Oyster sauce (HBOY thick)", 1, "tsp"),
    R("Shaoxing wine", 1, "tbsp"),
    R("Sugar", 0.5, "tsp"),
    R("White pepper (Easia)", 0.25, "tsp", q3="1/4 tsp"),
    R("Water or stock", 60, "ml"),
])
card.section("Stir-fry", [
    R("Eggs, beaten with a pinch of salt", 2, "x"),
    R("Red or green pepper, in strips", 1, "x"),
    R("Bean sprouts", 100, "g"),
    R("Spring onions, 4 cm lengths", 3, "x", q1="2", q3="4"),
    R("Garlic cloves, sliced", 2, "x"),
    R("Neutral oil, total", (3, 4), "tbsp"),
    R("Sesame oil (LKK), to finish", 0.5, "tsp"),
])
card.method([
    ("Noodles", "Wet noodles are already hydrated: rinse, loosen by hand and drain 10 min (if the pack says boil or soak, follow it). Mix the sauce."),
    ("Egg sheet", "Heat the wok on medium, add 1/2 tbsp oil, pour in the egg in a thin layer and cook 30-45 s. Slide out, roll, slice into ribbons."),
    ("Chicken", "Turn to high until smoking, add 1 tbsp oil and the chicken in one layer. Stir-fry 1-2 min until cooked. Tip out. 3 or 4 people: two batches."),
    ("Veg", "Add 1 tbsp oil, garlic, pepper and spring onion for 45-60 s. Add the bean sprouts for the last 15 s."),
    ("Noodles and sauce", "Add the noodles and pour the sauce over. Fold and toss gently 1-2 min until the noodles are evenly yellow and the sauce is absorbed."),
    ("Finish", "Return the chicken and egg, toss 20 s, then add the sesame oil off the heat. Serve at once."),
])
card.callout("Wok and heat notes", [
    "Fold, don't stir hard: wet vermicelli breaks and clumps if you rush it. Lift from the bottom with a spatula and chopsticks.",
    "Pour the sauce over the noodles, never onto bare hot steel: curry powder scorches in seconds.",
    "Blue steel care: curry sauces attack the seasoning. Rinse the wok with hot water immediately, dry over the heat, wipe with a thin film of oil.",
])
card.shopping(
    chi=["HDL wet rice vermicelli", "Kimlan light soy", "HBOY thick oyster sauce", "Yutaka or Taijade Shaoxing wine",
         "CY potato starch", "Easia white pepper", "LKK sesame oil", "Madras curry powder (home stock)"],
    tesco=["chicken thighs", "eggs", "red or green pepper", "bean sprouts", "spring onions", "garlic", "sugar", "neutral oil"])

if __name__ == "__main__":
    print(card.build())
