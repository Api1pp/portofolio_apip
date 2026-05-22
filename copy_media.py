# copy_media.py
import shutil
import os
from pathlib import Path

BASE_DIR  = Path(__file__).resolve().parent
MEDIA_DIR = BASE_DIR / 'media'
DOCS_DIR  = BASE_DIR / 'docs' / 'media'

def copy_media():
    if not MEDIA_DIR.exists():
        print("Folder media tidak ditemukan, skip.")
        return

    if DOCS_DIR.exists():
        shutil.rmtree(DOCS_DIR)

    shutil.copytree(MEDIA_DIR, DOCS_DIR)
    print(f"✅ Media berhasil dicopy ke {DOCS_DIR}")

if __name__ == '__main__':
    copy_media()