import os

ENTRY_TEXT = "Midnight Brown-Butter Honey Toast. One thick slice of white bread. Melt 1 tbsp salted butter in a pan until it smells nutty and foams, 2 minutes. Fry the bread 90 seconds a side until the edges turn dark gold and crisp. Plate it, drizzle 1 tbsp honey over the top, and finish with a pinch of flaky salt and a dusting of cinnamon. Eat it standing at the counter, over the sink, while the butter is still sizzling. The salt makes the honey taste like caramel; the cinnamon makes 1 a.m. taste like a decision you stand by."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
