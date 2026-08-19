import pytest

from models import StudySession, StudyArea



def test_study_session_str():
    session = StudySession("Python", 60)
    assert str(session) == "Python - 60 min"


def test_study_session_to_dict():
    session = StudySession("Python", 60)
    assert session.to_dict() == {"topic": "Python", "minutes": 60}


def test_add_session():

    area = StudyArea("Programming")
    session = StudySession("Python", 60)

    area.add_session(session)

    assert len(area.sessions) == 1
    assert area.sessions[0] is session


def test_find_session():
    area = StudyArea("Programming")
    session = StudySession("Python", 60)
    session2 = StudySession("Django", 40)

    area.add_session(session)
    area.add_session(session2)

    result = area.find_session("Django")

    assert result is session2


def test_find_session_not_found():
    area = StudyArea("Programming")
    session = StudySession("Python", 60)
    session2 = StudySession("Django", 40)

    area.add_session(session)
    area.add_session(session2)
    result = area.find_session("Java")

    assert result is None


def test_total_minutes():

    area = StudyArea("Programming")
    session = StudySession("Python", 60)
    session2 = StudySession("Django", 40)
    area.add_session(session)
    area.add_session(session2)

    result = area.total_minutes()

    assert result == 100


def test_total_minutes_empty():

    area = StudyArea("Programming")
    result = area.total_minutes()

    assert result == 0


@pytest.mark.parametrize(
    "topic, minutes",
    [
        ("Python", 60),
        ("Django", 40),
        ("English", 30)
    ]
)
def test_session_creation_parametrized(topic, minutes):
    session = StudySession(topic, minutes)

    assert session.topic == topic
    assert session.minutes == minutes


@pytest.mark.parametrize(
         "topic, minutes",
    [
        ("Python", -50),
        ("Java", 0),
        ("Ruby", -200)
    ]
)
def test_invalid_minutes_parametrized(topic, minutes):
    with pytest.raises(ValueError) as error:
        StudySession(topic, minutes)
    assert str(error.value) == "Minutes must be greater than 0"


def test_study_session_from_dict():

    result = StudySession.from_dict(
        {"topic": "Python", "minutes": 60}
    )

    assert result.topic == "Python"
    assert result.minutes == 60