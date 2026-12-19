import json
from pathlib import Path
from collections import Counter

file_path = Path("data/raw/conjectures_index.json")

with file_path.open(encoding="utf-8") as file:
    data = json.load(file)

conjectures = data["conjectures"]

sections = Counter(
    conjecture["section"]
    for conjecture in conjectures
)

print("\nSCIENTIFIC SECTIONS\n")

for section, count in sections.most_common():
    print(f"{section}: {count}")