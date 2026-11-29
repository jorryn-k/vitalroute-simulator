import pytest

import database.db as db

from services.tracking import init_tracking_db


@pytest.fixture(autouse=True)
def test_database(tmp_path, monkeypatch):

    monkeypatch.setattr(
        db,
        "DB_PATH",
        tmp_path / "test.db"
    )

    db.init_db()
    db.init_blood_db()
    init_tracking_db()