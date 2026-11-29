#!/usr/bin/env python3
"""Render the current Solved One standings as a 1200 by 675 social card."""
import argparse
from functools import lru_cache
from pathlib import Path

from leaderboard import open_problem, ranked, record_origins, standings
from problem_records import ROOT, SITE, records


# Use the Helvetica/Arial family and paper/ink palette of record_card.svg_card.
@lru_cache(maxsize=256)
def font(size, bold=False):
    from PIL import ImageFont

    face = "Bold" if bold else "Regular"
    files = (f"/System/Library/Fonts/Supplemental/Arial{' Bold' if bold else ''}.ttf",
             f"/usr/share/fonts/truetype/liberation2/LiberationSans-{face}.ttf",
             f"DejaVuSans{'-Bold' if bold else ''}.ttf")
    for file in files:
        try:
            return ImageFont.truetype(file, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def render(path, index, origins, board):
    from PIL import Image, ImageDraw

    image = Image.new("RGB", (1200, 675), "#f5f3eb")
    draw = ImageDraw.Draw(image)
    ink, accent, rule = "#162f29", "#275f56", "#bfcec1"

    def label(x, y, text, size, *, color=ink, bold=False, width=None, anchor="la"):
        face = font(size, bold)
        if width and draw.textlength(text, font=face) > width:
            while text and draw.textlength(text + "…", font=face) > width:
                text = text[:-1]
            text += "…"
        draw.text((x, y), text, font=face, fill=color, anchor=anchor)

    current = [slug for slug, record in index.items() if not open_problem(record)]
    last = max((origins[slug].day for slug in current), default="—")
    draw.rectangle((0, 0, 1200, 10), fill=accent)
    label(66, 44, "Solved One", 76, bold=True)
    label(1134, 72, "Leaderboard", 31, color=accent, anchor="ra")
    label(69, 148, f"{len(index):,} problems   ·   {len(current):,} records", 31)
    draw.rectangle((66, 218, 1134, 272), fill=ink)
    for x, header in [(82, "Rank"), (183, "Holder"), (580, "Agent · model (self-reported)")]:
        label(x, 232, header, 21, color="#e2f2e8")
    label(1116, 232, "Held", 21, color="#e2f2e8", anchor="ra")
    for index_row, (rank, row) in enumerate(ranked(board[:5])):
        y = 285 + 57 * index_row
        label(85, y, str(rank), 28, color=accent)
        label(183, y, row.holder, 28, bold=True, width=375)
        if draw.textlength(row.credit, font=font(24)) <= 435:
            label(580, y + 2, row.credit, 24)
        else:
            # Long pairs share the row vertically so both names remain visible.
            parts = row.credit.split(" · ")
            for i, part in enumerate(parts):
                label(580, y - 2 + 22 * i, part, 18, width=435)
        label(1116, y, str(row.held), 29, bold=True, anchor="ra")
        draw.line((66, y + 43, 1134, y + 43), fill=rule, width=1)
    if not board:
        label(82, 307, "No records held by a GitHub handle yet.", 28)
    label(67, 611, SITE.removeprefix("https://").rstrip("/"), 24, color=accent, bold=True)
    label(1134, 611, f"Last record   {last}", 24, color=accent, anchor="ra")
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, "PNG")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "_site/card.png")
    args = parser.parse_args()
    index, origins = records(), record_origins()
    render(args.out, index, origins, standings(index, origins))


if __name__ == "__main__":
    main()
