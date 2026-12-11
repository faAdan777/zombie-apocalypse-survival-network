"""Generate deterministic location records for performance experiments.

This support file is supplied and is not itself assessed.
"""

import argparse
import csv
import random


TYPES = ["camp", "ranger_station", "water", "medical", "supply_depot"]
SUPPLY_OPTIONS = ["water", "food", "first_aid", "rope", "radio", "none"]


def generate_locations(count: int, filename: str, seed: int = 42) -> None:
    if count < 1:
        raise ValueError("count must be positive")
    rng = random.Random(seed)
    rows = []
    for index in range(1, count + 1):
        chosen = rng.sample(SUPPLY_OPTIONS[:-1], k=rng.randint(0, 3))
        rows.append({
            "location_id": f"X{index:06d}",
            "name": f"Generated Site {rng.randint(1, count * 3):06d}",
            "type": rng.choice(TYPES),
            "elevation": rng.randint(5, 2200),
            "risk_level": rng.randint(1, 5),
            "supplies": "|".join(chosen) if chosen else "none",
        })

    with open(filename, "w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("count", type=int)
    parser.add_argument("filename")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    generate_locations(args.count, args.filename, args.seed)
    print(f"Generated {args.count} records in {args.filename}")


if __name__ == "__main__":
    main()

