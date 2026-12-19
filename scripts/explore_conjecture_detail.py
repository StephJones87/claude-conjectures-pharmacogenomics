import json
from pathlib import Path

file_path = Path("data/raw/conjectures_index.json")

with file_path.open(encoding="utf-8") as file:
    data = json.load(file)

conjecture_id = "292"

conjecture = next(
    item for item in data["conjectures"]
    if item["id"] == conjecture_id
)

print(json.dumps(conjecture, indent=2))