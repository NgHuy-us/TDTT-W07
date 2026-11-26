from conftest import register


def post(client, **over):
    data = {"name": "Clean Code", "description": "d", "price": "250000", "tags": "programming"}
    data.update(over)
    return client.post("/stall/new", data=data, follow_redirects=True)


def test_post_book_and_publish_to_market(client):
    register(client)
    r = post(client)
    assert b"Clean Code" in r.data
    assert b"Clean Code" not in client.get("/search").data      # not on market yet
    client.post("/stall/1/market", data={"action": "publish"})
    assert b"Clean Code" in client.get("/search").data


def test_publish_immediately(client):
    register(client)
    post(client, publish="1")
    assert b"Clean Code" in client.get("/search").data


def test_rejects_invalid_book(client):
    register(client)
    r = post(client, price="1000000000", tags="")
    assert "Giá phải từ" in r.get_data(as_text=True) and "ít nhất 1 thẻ" in r.get_data(as_text=True)
    assert "Gian hàng chưa có sách" in client.get("/stall/").get_data(as_text=True)


def test_cannot_touch_other_sellers_book(client):
    register(client)
    post(client)
    client.post("/security/logout")
    register(client, username="other")
    assert client.post("/stall/1/market", data={"action": "publish"}).status_code == 404


def test_posting_requires_login(client):
    assert client.get("/stall/new").status_code == 302
