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
        "study/sermon-notes/index.html",
        "study/sermon-notes/prayer-that-keeps-going/index.html",
        "study/sermon-notes/faith-and-actions/index.html",
        "study/sermon-notes/the-good-neighbour/index.html",
        "study/sermon-notes/servant-leadership/index.html",
        "study/sermon-notes/forgiveness-with-wisdom/index.html",
        "study/sermon-notes/wisdom-in-words/index.html",
        "study/sermon-builder/index.html",
        "study/bible-stories/index.html",
        "study/bible-stories/joseph-and-his-brothers/index.html",
        "study/bible-stories/ruth-and-naomi/index.html",
        "study/bible-stories/david-and-goliath/index.html",
        "study/bible-stories/daniel-in-the-lions-den/index.html",
        "study/bible-stories/good-samaritan-story/index.html",
        "study/bible-stories/prodigal-son/index.html",
        "study/people/index.html",
        "study/people/moses/index.html",
        "study/people/ruth/index.html",
        "study/people/david/index.html",
        "study/people/esther/index.html",
        "study/people/daniel/index.html",
        "study/people/mary-magdalene/index.html",
        "study/people/peter/index.html",
        "study/people/paul/index.html",
        "study/questions/index.html",
        "study/devotions/index.html",
        "study/devotions/trust-when-plans-change/index.html",
        "study/devotions/gratitude-in-ordinary-life/index.html",
        "study/devotions/words-that-build/index.html",
        "study/devotions/patience-in-process/index.html",
        "study/devotions/serve-without-show/index.html",
        "study/devotions/rest-and-renewal/index.html",
        "study/devotions/hope-through-community/index.html",
        "study/seasons/index.html",
        "study/seasons/christmas/index.html",
        "study/seasons/good-friday/index.html",
        "study/seasons/easter-resurrection/index.html",
        "study/seasons/pentecost/index.html",
    }
    missing = required - names
    if missing:
        raise SystemExit("Offline ZIP missing required files: " + ", ".join(sorted(missing)))
print(f"Offline ZIP refreshed: {count} files, {archive.stat().st_size} bytes; integrity, media, book directory, quick reader, transliteration and Hindi Bible Study Center and BibleVani-inspired study resources verified.")
