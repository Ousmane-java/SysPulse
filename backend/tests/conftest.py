import os
import tempfile
from datetime import datetime

# La base de test doit être définie avant l'import de l'application
_tmp = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp}/test.sqlite3"

import pytest
from fastapi.testclient import TestClient

from database import Base, SessionLocal, engine
from main import app
from models import Article


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    db.add_all([
        Article(title="Noyau Linux", url="https://example.com/1", content="c1", summary="s1",
                category="Linux", published_at=datetime(2026, 1, 1)),
        Article(title="Cluster", url="https://example.com/2", content="c2", summary="s2",
                category="Cloud", published_at=datetime(2026, 2, 1)),
    ])
    db.commit()
    db.close()
    yield TestClient(app)
    Base.metadata.drop_all(bind=engine)
