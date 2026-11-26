import pytest
from bookstore import create_app


@pytest.fixture
def app(tmp_path):
    return create_app({"TESTING": True, "DATABASE": str(tmp_path / "t.db"),
                       "SECRET_KEY": "test"})


@pytest.fixture
def client(app):
    return app.test_client()


def register(client, username="huy", password="secret123", stall="Huy's books"):
    return client.post("/security/register", data={
        "username": username, "password": password, "stall_name": stall})
