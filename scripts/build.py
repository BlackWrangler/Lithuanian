#!/usr/bin/env python3
"""Build the vocabulary site from the downloaded CSV.

Usage: python3 scripts/build.py words.csv site/
Writes site/words.csv, site/words.txt, site/words.html, site/index.html.
Extend here later (charts by skill and topic).
"""
import csv, html, io, shutil, sys
from datetime import datetime, timezone

EXPECTED = ["#", "Lithuanian", "English", "Level", "Lesson", "Listen", "Read", "Say", "Spell"]

def fail(msg):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(1)

def main(src, out):
    raw = open(src, "rb").read()
    if not raw.strip():
        fail("downloaded CSV is empty")
    text = raw.decode("utf-8-sig")
    rows = list(csv.reader(io.StringIO(text)))
    header = [h.strip() for h in rows[0]]
    if header[:len(EXPECTED)] != EXPECTED:
        fail("unexpected header: %r" % header)
    col = {name: i for i, name in enumerate(header)}

    words = []
    for r in rows[1:]:
        r = r + [""] * (len(header) - len(r))
        lt = r[col["Lithuanian"]].strip()
        if not lt:
            continue
        words.append((lt, r[col["English"]].strip(), r[col["Level"]].strip()))
    n = len(words)
    if n == 0:
        fail("no words found")

    shutil.copyfile(src, out + "/words.csv")

    lines = ["MY LITHUANIAN VOCABULARY: %d words, one per line (Lithuanian – English, level)." % n]
    lines += ["%s – %s (%s)" % w for w in words]
    lines.append("End of vocabulary: %d words." % n)
    with open(out + "/words.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    items = "\n".join("<li>%s</li>" % html.escape(l) for l in lines)
    words_page = """<!DOCTYPE html>
<html lang="lt"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lithuanian vocabulary</title>
</head><body>
<ul>
%s
</ul>
</body></html>
""" % items
    with open(out + "/words.html", "w", encoding="utf-8") as f:
        f.write(words_page)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    page = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My Lithuanian vocabulary</title>
<style>body{font-family:system-ui,sans-serif;max-width:40rem;margin:2rem auto;padding:0 1rem;line-height:1.6}a{font-size:1.2rem}</style>
</head><body>
<h1>My Lithuanian vocabulary</h1>
<p>%d words.</p>
<ul><li><a href="words.txt">words.txt</a> (plain text, one word per line)</li>
<li><a href="words.html">words.html</a> (the same list as a web page)</li>
<li><a href="words.csv">words.csv</a> (full table with ratings)</li></ul>
<p>Last update: %s</p>
</body></html>
""" % (n, html.escape(now))
    with open(out + "/index.html", "w", encoding="utf-8") as f:
        f.write(page)
    print("OK: %d words" % n)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
