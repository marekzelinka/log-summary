from dataclasses import dataclass, field

from utils import today


@dataclass
class Entry:
    description: str
    calories: int
    date: str = field(default_factory=today)

    def __str__(self) -> str:
        return f"{self.description} ({self.calories} kcal) on {self.date}"
