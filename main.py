"""Write one short midnight toast recipe to /output/entry.txt."""

import os

RECIPE = (
    "Midnight Chili-Crisp Egg Toast: Take 1 thick slice of sourdough. "
    "Melt 1 tsp butter in a small pan on medium until it foams; toast "
    "the bread 2 minutes per side until deep-gold, crisp at the edges, "
    "and smelling nutty. In the same pan, crack in 1 egg, cover "
    "2 minutes until the whites set but the yolk still wobbles and "
    "stays glossy. Slide the egg onto the toast, spoon over 1 tsp "
    "chili crisp with its red oil, break the yolk, and eat at once: "
    "shattering crust, molten yolk, warm spice, and buttery crumbs "
    "in every bite."
)


def main():
    if not RECIPE.strip():
        raise ValueError("recipe must not be only whitespace")
    if not 1 <= len(RECIPE) <= 600:
        raise ValueError(f"recipe length {len(RECIPE)} is outside 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(len(RECIPE))


if __name__ == "__main__":
    main()
