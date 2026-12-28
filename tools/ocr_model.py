"""Fetch the OCR's text-reading model, PP-OCRv6 small (Apache-2.0), into kanzonas/ocr_models/.

The model that comes with rapidocr_onnxruntime (PP-OCRv3, Chinese and English) has no ñ, ç, ê,
œ, ö, ß, ø or å, so OCR on a Spanish, French or German page lost those letters; this one reads
them, Chinese and English as well, at the same speed. It is taken out of RapidOCR's own
package on PyPI (rapidocr 3.10.1, which ships it) without installing that package: the
package, then the model in it, must have the SHA-256 recorded here (the model's is the one in
the package's default_models.yaml). The file is not kept in git (21 MB); every build runs this
before PyInstaller, which bundles it with the rest of kanzonas/ (--collect-data kanzonas), and
the self-test fails a build without it. Running from source without it, OCR uses the old model.

    python tools/ocr_model.py            fetch it if it's missing or not the one recorded
    python tools/ocr_model.py --check    exit 1 if it isn't there as recorded
"""
import hashlib
import os
import sys
import tempfile
import urllib.request
import zipfile

WHEEL = ("https://files.pythonhosted.org/packages/95/6b/9867b4316ef83931a631470c9a79145a4f1206"
         "866085363b012b7bf58c75/rapidocr-3.10.1-py3-none-any.whl")
WHEEL_SHA256 = "2ee479ab844a802aaffb22b8dd3ae05b5a5f73094578cfdd533c16bf8431a31d"
MEMBER = "rapidocr/models/PP-OCRv6_rec_small.onnx"
MODEL_SHA256 = "6f327246b50388f3c176ae304bd95767ea6dc0c9ae92153ef8cbe210b3c14884"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(ROOT, "kanzonas", "ocr_models", os.path.basename(MEMBER))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def present():
    return os.path.isfile(TARGET) and sha256(TARGET) == MODEL_SHA256


def fetch():
    with tempfile.TemporaryDirectory() as tmp:
        wheel = os.path.join(tmp, "rapidocr.whl")
        urllib.request.urlretrieve(WHEEL, wheel)
        got = sha256(wheel)
        if got != WHEEL_SHA256:
            raise SystemExit("rapidocr wheel: SHA-256 %s, not the recorded %s" % (got, WHEEL_SHA256))
        with zipfile.ZipFile(wheel) as z:
            data = z.read(MEMBER)
        if hashlib.sha256(data).hexdigest() != MODEL_SHA256:
            raise SystemExit("%s: not the recorded SHA-256" % MEMBER)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    part = TARGET + ".part"
    with open(part, "wb") as f:
        f.write(data)
    os.replace(part, TARGET)


def main(argv):
    if "--check" in argv:
        ok = present()
        print("%s %s" % (TARGET, "is the recorded model" if ok else "is missing or not the recorded model"))
        return 0 if ok else 1
    if present():
        print("%s is already the recorded model" % TARGET)
        return 0
    fetch()
    print("fetched %s (%d bytes)" % (TARGET, os.path.getsize(TARGET)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
