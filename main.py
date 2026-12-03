import os

TEXT = """2 eggs, 1 tbsp butter, 1 tbsp cream, salt, pepper, 2 tbsp grated Gruyere, 1 tbsp chopped chives.
Melt butter in an 8-inch pan over medium-low until it foams, 1 min. Beat eggs with cream and a pinch of salt 20 seconds, until just combined. Pour in, stir slowly with a spatula 30 seconds, then stop and let it set 40 seconds. Tilt the pan, fold the near third over, slide onto a warm plate, fold again. Rest 30 seconds. Scatter Gruyere and chives on top.
Variations: (1) Mushroom and thyme: saute 3 sliced mushrooms in the butter 2 min first. (2) Smoked salmon: fold in 2 tbsp torn salmon and dill instead of cheese.
Tips: (1) Pull the pan off the heat while the top still glistens; it finishes on the plate. (2) Salt the eggs, never the pan. (3) A cold plate steals the fluff, warm it first.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
