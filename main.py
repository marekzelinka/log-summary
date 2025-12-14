import csv
import logging
from pathlib import Path
from typing import Iterator

from config import ACTIVITIES_CSV, FOOD_CSV
from entry import Entry
from utils import today

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s"
)


def append_entry(filename: Path, entry: Entry) -> None:
    with open(filename, "a", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["date", "description", "calories"])
        writer.writerow(
            {
                "date": entry.date,
                "description": entry.description,
                "calories": entry.calories,
            }
        )

    logging.info(f"Appended to {filename}: {entry}")


def read_entries(filename: Path) -> Iterator[Entry]:
    with open(filename, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            yield Entry(
                description=row["description"],
                calories=int(row["calories"]),
                date=row["date"],
            )


def run_day_summary(date: str) -> None:
    food = list[Entry](read_entries(FOOD_CSV))
    activity = list[Entry](read_entries(ACTIVITIES_CSV))

    food_total = sum(entry.calories for entry in food if entry.date == date)
    activity_total = sum(entry.calories for entry in activity if entry.date == date)
    net = food_total - activity_total

    print(f"\nSummary for {date}")
    print(f"  🍎 Food:     {food_total} kcal")
    print(f"  🏃 Activity: {activity_total} kcal")
    print(f"  ⚖️  Net:       {net} kcal")


def main() -> None:
    append_entry(FOOD_CSV, Entry(description="Banana", calories=100))
    append_entry(ACTIVITIES_CSV, Entry(description="Running", calories=300))
    run_day_summary(today())


if __name__ == "__main__":
    main()
