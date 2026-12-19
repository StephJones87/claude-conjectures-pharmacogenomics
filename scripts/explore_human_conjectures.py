import json
from pathlib import Path

file_path = Path("data/raw/conjectures_index.json")

with file_path.open(encoding="utf-8") as file:
    data = json.load(file)

conjectures = data["conjectures"]

for conjecture in conjectures:
    if conjecture["section"] == "animals-and-humans":
        print(f"\nID: {conjecture['id']}")
        print(f"Title: {conjecture['title']}")
        print(f"Summary: {conjecture['card']['text']}")