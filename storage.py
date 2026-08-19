import json
from models import StudyArea

def save_area(area: StudyArea, filename: str = "study_area.json") -> None:
    """Save study area to a JSON file."""

    with open(filename, "w", encoding="UTF-8") as file:
        json.dump(area.to_dict(), file, indent=4)


def load_area(filename: str = "study_area.json") -> StudyArea | str:
    """Load study area from a JSON file."""

    try:
        with open(filename, "r", encoding="UTF-8") as file:
            return StudyArea.from_dict(json.load(file))
    except FileNotFoundError:
        return "File not found"
    except json.JSONDecodeError:
        return "Invalid JSON"