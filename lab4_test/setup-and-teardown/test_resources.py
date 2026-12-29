from pathlib import Path
import pytest


@pytest.fixture
def temporary_note(tmp_path):
    file_path = tmp_path / "note.txt"
    file_path.write_text("fixture setup completed", encoding="utf-8")
    yield file_path
    # tmp_path is automatically cleaned by pytest after the test.


def test_temporary_file_is_created(temporary_note):
    assert temporary_note.exists()
    assert temporary_note.read_text(encoding="utf-8") == "fixture setup completed"


class FakeDatabase:
    def __init__(self):
        self.connected = False
        self.rows = []

    def connect(self):
        self.connected = True

    def close(self):
        self.connected = False


@pytest.fixture
def database():
    db = FakeDatabase()
    db.connect()
    yield db
    db.close()


def test_database_fixture_connects_before_test(database):
    assert database.connected is True


def test_database_fixture_starts_with_empty_rows(database):
    assert database.rows == []