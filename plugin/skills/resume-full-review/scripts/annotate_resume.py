# /// script
# requires-python = ">=3.8"
# dependencies = ["pypdf>=4", "pdfplumber>=0.10"]
# ///
"""Add review notes to a resume PDF as clickable highlights.

    python annotate_resume.py input.pdf notes.json marked-up.pdf

notes.json is a list of {"find": "text copied from the PDF", "kind": "change", "note": "..."}.
Kinds: change (yellow), strong (green). Exit code 1 means some notes were not placed,
2 means nothing was written.
"""

from __future__ import annotations

import io
import json
import sys
import unicodedata
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pdfplumber
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Highlight
from pypdf.errors import PyPdfError
from pypdf.generic import ArrayObject, FloatObject, NameObject, NumberObject, RectangleObject, TextStringObject

COLORS = {"change": "ffe08a", "strong": "a9e5a9"}
BULLETS = set("•◦▪‣●○·*-–—")
MAX_GAP = 2.0  # wider than this many line heights is another column, not a space
Box = Tuple[float, float, float, float]


def simplify(text: str) -> str:
    """No spaces, accents or case, so line breaks cannot block a match. Symbols stay: C++ is not C#."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(c for c in decomposed if not c.isspace() and not unicodedata.combining(c)).casefold()


def page_index(page: pdfplumber.page.Page) -> Tuple[str, List[dict]]:
    text, sources = "", []
    for char in page.chars:
        simple = simplify(char["text"])
        text += simple
        sources += [char] * len(simple)
    return text, sources


def line_boxes(chars: List[dict]) -> List[Box]:
    """One box per printed line, as (x0, y0, x1, y1)."""
    lines: List[List[float]] = []
    for c in chars:
        middle = (c["y0"] + c["y1"]) / 2
        near = lines and c["x0"] - lines[-1][2] < MAX_GAP * (c["y1"] - c["y0"])
        if near and lines[-1][1] <= middle <= lines[-1][3]:
            box = lines[-1]
            lines[-1] = [min(box[0], c["x0"]), min(box[1], c["y0"]), max(box[2], c["x1"]), max(box[3], c["y1"])]
        else:
            lines.append([c["x0"], c["y0"], c["x1"], c["y1"]])
    return [(b[0], b[1], b[2], b[3]) for b in lines]


def starts_line(chars: List[dict], start: int) -> bool:
    """True at the start of a printed line, or right after its bullet mark."""
    if start == 0 or chars[start - 1]["text"] in BULLETS:
        return True
    before, here = chars[start - 1], chars[start]
    return not before["y0"] <= (here["y0"] + here["y1"]) / 2 <= before["y1"]


def find_place(pages: List[Tuple[str, List[dict]]], wanted: str, used: List[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    """The first unused match that starts a line, else the only match. Never a guess between several."""
    places = []
    for number, (text, _) in enumerate(pages):
        start = text.find(wanted) if wanted else -1
        while start != -1:
            if (number, start) not in used:
                places.append((number, start))
            start = text.find(wanted, start + 1)
    for number, start in places:
        if starts_line(pages[number][1], start):
            return number, start
    return places[0] if len(places) == 1 else None


def highlight(boxes: List[Box], kind: str, note: str) -> Highlight:
    quads: List[float] = []
    for x0, y0, x1, y1 in boxes:
        quads += [x0, y1, x1, y1, x0, y0, x1, y0]
    rect = (min(quads[0::2]), min(quads[1::2]), max(quads[0::2]), max(quads[1::2]))
    mark = Highlight(
        rect=rect, quad_points=ArrayObject([FloatObject(q) for q in quads]),
        highlight_color=COLORS[kind], printing=True,
    )
    mark[NameObject("/Contents")] = TextStringObject(note)
    mark[NameObject("/T")] = TextStringObject(f"Resume review: {kind}")
    return mark


def annotate(source: Path, notes: List[Dict[str, str]], target: Path) -> List[str]:
    """Write the marked-up copy and return the notes that could not be placed."""
    if target.exists() and source.samefile(target):
        raise ValueError("the output must be a new file, not the original")
    for item in notes:
        if item.get("kind") not in COLORS or not item.get("find") or not item.get("note"):
            raise ValueError(f"each note needs find, note and a kind ({', '.join(COLORS)}): {item}")
    reader = PdfReader(str(source))
    if reader.is_encrypted:
        raise ValueError("this PDF is password protected; ask the owner for an unprotected copy")
    writer = PdfWriter(clone_from=reader)
    # Read the text from a copy with no rotation and its origin at 0, 0, so that the positions
    # pdfplumber reports are the page's own coordinates, which is what PDF notes use.
    upright = PdfWriter(clone_from=reader)
    for page in upright.pages:
        page[NameObject("/Rotate")] = NumberObject(0)
        page.mediabox = page.cropbox = RectangleObject([0, 0, page.mediabox.right, page.mediabox.top])
    plain = io.BytesIO()
    upright.write(plain)
    missing: List[str] = []
    with pdfplumber.open(plain) as pdf:
        pages = [page_index(page) for page in pdf.pages]
        used: List[Tuple[int, int]] = []
        for item in notes:
            wanted = simplify(item["find"])
            place = find_place(pages, wanted, used)
            if place is None:
                missing.append(item["find"])
                continue
            used.append(place)
            number, start = place
            boxes = line_boxes(pages[number][1][start:start + len(wanted)])
            writer.add_annotation(number, highlight(boxes, item["kind"], item["note"]))
    writer.write(str(target))
    return missing


def main() -> int:
    if len(sys.argv) != 4:
        sys.stderr.write(f"{__doc__}\n")
        return 2
    source, notes_file, target = (Path(a) for a in sys.argv[1:])
    notes = json.loads(notes_file.read_text(encoding="utf-8"))
    try:
        missing = annotate(source, notes, target)
    except (ValueError, PyPdfError) as error:
        sys.stderr.write(f"nothing written: {error}\n")
        return 2
    sys.stdout.write(f"placed {len(notes) - len(missing)} of {len(notes)} notes in {target}\n")
    for text in missing:
        sys.stdout.write(f"NOT PLACED: {text}\n")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
