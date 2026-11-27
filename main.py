# main.py — Sum up 26 November's world news in one image (make.fun)
# Python 3.13, no network, deterministic.
# Copies the bundled image to /output/entry.png (JPEG bytes, name stays entry.png).
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "news-image-20261126-entry.jpg"),
        "/output/entry.png",
    )

if __name__ == "__main__":
    main()
