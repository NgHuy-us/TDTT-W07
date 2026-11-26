import io

import pytest
from PIL import Image

from bookstore.image_verifier import DetectorUnavailable
from conftest import register


def png(w=400, h=600, fmt="PNG"):
    buf = io.BytesIO()
    Image.new("RGB", (w, h), (20, 80, 50)).save(buf, fmt)
    buf.seek(0)
    return buf


def post(client, image, filename="cover.png"):
    return client.post("/stall/new", data={
        "name": "Clean Code", "price": "250000", "tags": "it",
        "image": (image, filename)}, content_type="multipart/form-data",
        follow_redirects=True)


@pytest.fixture
def detector(app):
    state = {"sensitive": False, "fail": False}

    def fake(img):
        if state["fail"]:
            raise DetectorUnavailable
        return state["sensitive"]
    app.config["NSFW_DETECTOR"] = fake
    return state


def text(r):
    return r.get_data(as_text=True)


def test_clean_image_is_saved_and_shown(client, detector):
    register(client)
    r = post(client, png())
    assert "Đã thêm" in text(r) and "/uploads/" in text(r)


def test_sensitive_image_rejected(client, detector):
    register(client)
    detector["sensitive"] = True
    r = post(client, png())
    assert "nội dung nhạy cảm" in text(r)
    assert "Gian hàng chưa có sách" in text(client.get("/stall/"))


def test_fail_closed_when_detector_unavailable(client, detector):
    register(client)
    detector["fail"] = True
    assert "chưa sẵn sàng" in text(post(client, png()))


def test_fake_image_rejected(client, detector):
    register(client)
    r = post(client, io.BytesIO(b"<?php echo 1; ?>"), "evil.png")
    assert "không phải là ảnh hợp lệ" in text(r)


def test_wrong_extension_rejected(client, detector):
    register(client)
    assert "JPG, PNG hoặc WEBP" in text(post(client, png(), "cover.gif"))


def test_too_small_image_rejected(client, detector):
    register(client)
    assert "Kích thước ảnh" in text(post(client, png(50, 50)))


def test_image_is_optional(client, detector):
    register(client)
    r = client.post("/stall/new", data={"name": "B", "price": "50000", "tags": "x"},
                    follow_redirects=True)
    assert "Đã thêm" in text(r)
