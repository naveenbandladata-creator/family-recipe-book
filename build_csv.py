"""Read every recipe, write one table: recipes.csv"""
import csv, glob

rows = []
for f in sorted(glob.glob("*.md")):
    if f == "README.md":
        continue
    lines = open(f).read().splitlines()
    ingredients = [l for l in lines if l.startswith("- ")]
    minutes = ""
    for l in lines:
        if l.startswith(("Soak: ", "Time: ")):
            value = l.split(": ")[1]
            if value.isdigit():
                minutes = int(minutes or 0) + int(value)
    rows.append([f[:-3], len(ingredients), minutes])

with open("recipes.csv", "w", newline="") as out:
    csv.writer(out).writerows([["recipe", "ingredients", "minutes"]] + rows)
print(len(rows), "recipes written")
