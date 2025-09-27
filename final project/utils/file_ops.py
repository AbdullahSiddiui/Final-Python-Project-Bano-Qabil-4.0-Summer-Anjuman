import csv
from typing import List, Dict

def export_to_csv(filename: str, data: List[Dict]):
    """Write list of dictionaries to a CSV file in project root."""
    if not data:
        # create an empty file with header if you want, but we'll return
        return
    keys = list(data[0].keys())
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
