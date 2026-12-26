#!/usr/bin/env python3
"""Refresh the downloadable offline site archive after build-time page generation."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import os
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist").resolve()
archive = root / "downloads" / "hindi-bible-offline.zip"
if not archive.parent.exists():
    raise SystemExit("downloads directory missing")
temporary = archive.with_suffix(".tmp.zip")
count = 0
with ZipFile(temporary, "w", compression=ZIP_DEFLATED, compresslevel=8) as zf:
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path in (archive, temporary):
            continue
        zf.write(path, path.relative_to(root).as_posix())
        count += 1
os.replace(temporary, archive)
with ZipFile(archive, "r") as zf:
    bad = zf.testzip()
    if bad:
        raise SystemExit("Offline ZIP integrity check failed: " + bad)
    names = set(zf.namelist())
    required = {
        "media/index.html",
        "media/audio/index.html",
        "media/video/index.html",
        "books/index.html",
        "reader/index.html",
        "transliteration/index.html",
        "passage/index.html",
        "languages/index.html",
        "embed/index.html",
        "study/index.html",
        "study/articles/index.html",
        "study/articles/how-to-study-the-bible/index.html",
        "study/articles/read-the-bible-in-context/index.html",
        "study/articles/prayer-in-daily-life/index.html",
        "study/articles/faith-in-hard-times/index.html",
        "study/articles/forgiveness-and-reconciliation/index.html",
        "study/articles/wisdom-for-decisions/index.html",
        "study/articles/build-a-bible-reading-habit/index.html",
        "study/faq/index.html",
        "study/worksheets/index.html",
        "study/prayer-journal/index.html",
        "study/reflection/index.html",
        "study/videos/index.html",
        "study/gallery/index.html",
        "study/community/index.html",
    }
    missing = required - names
    if missing:
        raise SystemExit("Offline ZIP missing required files: " + ", ".join(sorted(missing)))
print(f"Offline ZIP refreshed: {count} files, {archive.stat().st_size} bytes; integrity, media, book directory, quick reader, transliteration and Hindi Bible Study Center verified.")
