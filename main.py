# main.py — Sum up 26 November's world news in one image (make.fun)
# Python 3.13, no network, deterministic.
# Copies the bundled image to /output/entry.png (JPEG bytes, name stays entry.png).
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(HERE, "news-image-20261126-entry.jpg")
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("copied image size does not match the source image")
    with open(dst, "rb") as f:
        if f.read(2) != b"\xff\xd8":
            raise RuntimeError("copied image does not start with the JPEG magic bytes")

if __name__ == "__main__":
    main()
