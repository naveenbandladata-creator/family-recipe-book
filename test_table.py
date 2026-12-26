import csv, subprocess, sys

subprocess.run([sys.executable, "build_csv.py"], check=True)
rows = list(csv.DictReader(open("recipes.csv")))

def test_has_rows():
    assert len(rows) > 0

def test_every_recipe_has_minutes():
    missing = [r["recipe"] for r in rows if r["minutes"] == ""]
    assert missing == []
