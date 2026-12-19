import json
from pathlib import Path

file_path = Path("data/raw/conjectures_index.json")

with file_path.open(encoding="utf-8") as file:
    data = json.load(file)

for key, value in data.items():
    print(f"\nKey: {key}")
    print(f"Type: {type(value).__name__}")

    if isinstance(value, (list, dict)):
        print(f"Length: {len(value)}")
    else:
        print(f"Value: {value}")

conjectures = data["conjectures"]

first_conjecture = conjectures[0]

print("\nFirst conjecture:")
print(json.dumps(first_conjecture, indent=2))