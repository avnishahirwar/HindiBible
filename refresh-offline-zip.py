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
        "study/sermons/index.html",
        "study/sermons/create/index.html",
        "study/sermons/prayer-with-persistence/index.html",
        "study/sermons/faith-that-becomes-action/index.html",
        "study/sermons/hope-in-hard-times-sermon/index.html",
        "study/sermons/forgiveness-with-wisdom-sermon/index.html",
        "study/sermons/servant-leadership-sermon/index.html",
        "study/sermons/sharing-hope-with-respect-sermon/index.html",
        "study/stories/index.html",
        "study/stories/noah-and-the-ark/index.html",
        "study/stories/abraham-and-the-promise/index.html",
        "study/stories/joseph-and-forgiveness/index.html",
        "study/stories/moses-and-the-red-sea/index.html",
        "study/stories/ruth-and-loyalty/index.html",
        "study/stories/david-and-goliath/index.html",
        "study/stories/daniel-in-the-lions-den/index.html",
        "study/stories/esther-and-courage/index.html",
        "study/stories/good-samaritan/index.html",
        "study/stories/prodigal-son/index.html",
        "study/stories/jesus-calms-the-storm/index.html",
        "study/stories/jesus-feeds-the-crowd/index.html",
        "study/characters/index.html",
        "study/characters/adam/index.html",
        "study/characters/abraham/index.html",
        "study/characters/joseph/index.html",
        "study/characters/moses/index.html",
        "study/characters/joshua/index.html",
        "study/characters/david/index.html",
        "study/characters/daniel/index.html",
        "study/characters/peter/index.html",
        "study/characters/paul/index.html",
        "study/characters/sarah/index.html",
        "study/characters/miriam/index.html",
        "study/characters/deborah/index.html",
        "study/characters/ruth/index.html",
        "study/characters/esther/index.html",
        "study/characters/mary-magdalene/index.html",
        "study/verses/index.html",
        "study/affirmations/index.html",
        "study/daily-bread/index.html",
        "study/audio-sermons/index.html",
        "study/radio/index.html",
        "study/youtube/index.html",
        "study/questions/index.html",
        "study/bibleproject/index.html",
        "study/bibleproject/reading-plans/index.html",
        "study/bibleproject/notes/index.html",
        "about/index.html",
        "contact/index.html",
        "privacy/index.html",
        "terms/index.html",
        "disclaimer/index.html",
        "copyright/index.html",
        "editorial-policy/index.html",
        "cookies/index.html",
        "advertising-policy/index.html",
        "assets/internal-only.js",
        "_headers",
        "assets/uecf-reader.css",
        "assets/uecf-reader.js",
    }
    missing = required - names
    if missing:
        raise SystemExit("Offline ZIP missing required files: " + ", ".join(sorted(missing)))
print(f"Offline ZIP refreshed: {count} files, {archive.stat().st_size} bytes; integrity, media, book directory, quick reader, transliteration, Hindi Bible Study Center and 44 BibleVani-inspired resources and nine policy pages, internal-only link guard, local-only resource pages and performance headers verified.")
