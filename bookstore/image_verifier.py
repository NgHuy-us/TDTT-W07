"""Image Verifier: checks a book cover before it can be posted.

Steps (all must pass):
1. File type   - only JPG / PNG / WEBP, checked by real content (Pillow), not just extension
2. File size   - at most MAX_IMAGE_BYTES
3. Dimensions  - between MIN_SIDE and MAX_SIDE pixels
4. Sensitive   - NSFW detector (NudeNet, runs offline) must not find exposed nudity
The image is then re-encoded to JPEG, which strips EXIF/GPS metadata and any
hidden payload appended to the file.
"""
import io

from flask import current_app
from PIL import Image, UnidentifiedImageError

ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}
ALLOWED_EXT = {"jpg", "jpeg", "png", "webp"}
MAX_IMAGE_BYTES = 5 * 1024 * 1024
MIN_SIDE, MAX_SIDE = 200, 6000
OUTPUT_MAX_SIDE = 1600
NSFW_THRESHOLD = 0.5
NSFW_LABELS = {
    "FEMALE_BREAST_EXPOSED", "FEMALE_GENITALIA_EXPOSED", "MALE_GENITALIA_EXPOSED",
    "BUTTOCKS_EXPOSED", "ANUS_EXPOSED",
}

Image.MAX_IMAGE_PIXELS = MAX_SIDE * MAX_SIDE  # guard against decompression bombs

_detector = None


class DetectorUnavailable(Exception):
    pass


def nudenet_is_sensitive(img):
    """Default detector. Returns True if the image contains exposed nudity."""
    global _detector
    if _detector is None:
        try:
            from nudenet import NudeDetector
        except ImportError as e:
            raise DetectorUnavailable from e
        _detector = NudeDetector()
    buf = io.BytesIO()
    img.save(buf, "JPEG")
    for det in _detector.detect(buf.getvalue()):
        if det["class"] in NSFW_LABELS and det["score"] >= NSFW_THRESHOLD:
            return True
    return False


def _is_sensitive(img):
    detector = current_app.config.get("NSFW_DETECTOR") or nudenet_is_sensitive
    return detector(img)


def verify_image(file_storage):
    """Return (jpeg_bytes, []) if the image is accepted, else (None, [errors]).
    Returns (None, []) when no file was uploaded (cover image is optional)."""
    if file_storage is None or not file_storage.filename:
        return None, []

    ext = file_storage.filename.rsplit(".", 1)[-1].lower() if "." in file_storage.filename else ""
    if ext not in ALLOWED_EXT:
        return None, ["Ảnh phải có định dạng JPG, PNG hoặc WEBP."]

    data = file_storage.read(MAX_IMAGE_BYTES + 1)
    if len(data) > MAX_IMAGE_BYTES:
        return None, [f"Ảnh tối đa {MAX_IMAGE_BYTES // (1024 * 1024)} MB."]

    try:
        with Image.open(io.BytesIO(data)) as probe:
            probe.verify()                      # detects truncated/corrupt files
        img = Image.open(io.BytesIO(data))
        if img.format not in ALLOWED_FORMATS:
            return None, ["Ảnh phải có định dạng JPG, PNG hoặc WEBP."]
        img.load()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError, SyntaxError):
        return None, ["Tệp tải lên không phải là ảnh hợp lệ."]

    w, h = img.size
    if min(w, h) < MIN_SIDE or max(w, h) > MAX_SIDE:
        return None, [f"Kích thước ảnh phải từ {MIN_SIDE} đến {MAX_SIDE} pixel mỗi cạnh."]

    img = img.convert("RGB")
    try:
        if _is_sensitive(img):
            return None, ["Ảnh bị từ chối vì chứa nội dung nhạy cảm."]
    except DetectorUnavailable:
        # Fail closed: never publish an image we could not check.
        return None, ["Hệ thống kiểm duyệt ảnh chưa sẵn sàng, vui lòng thử lại sau."]

    img.thumbnail((OUTPUT_MAX_SIDE, OUTPUT_MAX_SIDE))
    out = io.BytesIO()
    img.save(out, "JPEG", quality=85)            # re-encode: drops EXIF / hidden data
    return out.getvalue(), []
