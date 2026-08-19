from models import StudyArea, StudySession
from storage import save_area, load_area


def main() -> None:
    """Run the Study Tracker application."""

    area = StudyArea(input("Enter the name of study area: "))

    session1 = StudySession(
        input("Enter the name of course: "), 
        int(input("Enter the quantity of minutes: "))
    ) 
    session2 = StudySession(
        input("Enter the name of course: "), 
        int(input("Enter the quantity of minutes: "))
    )

    area.add_session(session1)
    area.add_session(session2)
    save_area(area)

    loaded_area = load_area()

    if isinstance(loaded_area, str):
        print(loaded_area)
        return
    
    print(loaded_area.name)
    for session in loaded_area.sessions:
        print(session)

    print(f"Total minutes: {loaded_area.total_minutes()}")


if __name__ == "__main__":
    main()