from bookstore.db import get_db
from conftest import register


def test_stall_requires_password(client):
    r = client.get("/stall/")
    assert r.status_code == 302 and "/security/login" in r.headers["Location"]


def test_register_creates_one_stall_and_hashes_password(app, client):
    register(client)
    with app.app_context():
        seller = get_db().execute("SELECT * FROM seller").fetchone()
        assert seller["password_hash"] != "secret123"
        assert get_db().execute("SELECT COUNT(*) FROM stall").fetchone()[0] == 1
    assert b"Huy&#39;s books" in client.get("/stall/").data


def test_seller_cannot_have_second_stall(app, client):
    register(client)
    r = register(client, stall="Second stall")
    assert "đã tồn tại" in r.get_data(as_text=True)
    with app.app_context():
        assert get_db().execute("SELECT COUNT(*) FROM stall").fetchone()[0] == 1


def test_login_wrong_and_right_password(client):
    register(client)
    client.post("/security/logout")
    r = client.post("/security/login", data={"username": "huy", "password": "nope"})
    assert "Sai tên đăng nhập" in r.get_data(as_text=True)
    r = client.post("/security/login", data={"username": "huy", "password": "secret123"})
    assert r.status_code == 302
    assert client.get("/stall/").status_code == 200
