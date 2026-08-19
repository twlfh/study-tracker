from typing import Self, TypedDict

class StudySessionData(TypedDict):
    topic: str
    minutes: int


class StudyAreaData(TypedDict):
    name: str
    sessions: list[StudySessionData]


class StudySession:
    """Represents one study session."""

    def __init__(self, topic: str, minutes: int) -> None:
        if minutes <= 0:
            raise ValueError("Minutes must be greater than 0")
        self.topic = topic
        self.minutes = minutes
        
    def __str__(self) -> str:
        return f"{self.topic.capitalize()} - {self.minutes} min"
    
    def to_dict(self) -> StudySessionData:
        """Convert session to dictionary."""

        result: StudySessionData = {
            "topic": self.topic,
            "minutes": self.minutes
        }
        return result
    
    @classmethod
    def from_dict(cls, data: StudySessionData) -> Self:
        """Create session from dictionary."""

        return cls(data["topic"], data["minutes"])


class StudyArea:
    """Stores and manages study sessions."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.sessions: list[StudySession] = []

    def add_session(self, session: StudySession) -> None:
        self.sessions.append(session)

    def find_session(self, topic: str) -> StudySession | None:
        """Find a session by topic."""

        for session in self.sessions:
            if session.topic == topic:
                return session
        return None
    
    def total_minutes(self) -> int:
        """Return total study time in minutes."""

        total = 0
        for session in self.sessions:
            total += session.minutes
        return total
    
    def to_dict(self) -> StudyAreaData:
        """Convert study area to dictionary."""

        data = [session.to_dict() for session in self.sessions]
        result: StudyAreaData = {
            "name": self.name,
            "sessions": data
        }
        return result
    
    @classmethod
    def from_dict(cls, data: StudyAreaData) -> Self:
        """Create study area from dictionary."""
        area = cls(data["name"])
        for session_data in data["sessions"]:
            session = StudySession.from_dict(session_data)
            area.add_session(session)
        return area