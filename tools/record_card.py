#!/usr/bin/env python3
"""Render a shareable SVG from a Solved One problem record."""

import argparse
from pathlib import Path
import sys
from textwrap import wrap
from xml.sax.saxutils import escape

from problem_records import holder_text, records

BEAT_IT = "Beat it: github.com/rpinho/solved-one"


def text_lines(lines, x, y, line_height):
    return "\n".join(
        f'    <text x="{x}" y="{y + index * line_height}">{escape(line)}</text>'
        for index, line in enumerate(lines)
    )


def score_lines(value):
    numerator, slash, denominator = value.partition("/")
    if len(value) > 42 and slash and numerator.isdecimal() and denominator.isdecimal():
        # Keep each integer intact when wrapping an exact fraction.
        return [numerator + slash, denominator]
    return wrap(value, width=42, break_on_hyphens=False)


def svg_card(record):
    name, value, holder = record["name"], record["value"], holder_text(record)
    label = f"{name}. Current best: {value}. Holder: {holder}."
    titles = wrap(name, width=38, break_on_hyphens=False)
    scores = score_lines(value)
    holders = wrap(holder, width=56, break_on_hyphens=False)
    score_size = min(74, int(1520 / max(map(len, scores))), 113 // len(scores))
    score_height = round(score_size * 1.23)
    score_y = 400 + score_size // 3 - (len(scores) - 1) * score_height // 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img" aria-labelledby="title description">
  <title id="title">{escape(name)} · Solved One</title>
  <desc id="description">{escape(label)} {BEAT_IT}</desc>
  <rect width="1200" height="675" fill="#f5f3eb"/>
  <path d="M0 0H1200V10H0Z" fill="#287367"/>
  <g font-family="Helvetica, Arial, sans-serif">
    <text x="72" y="69" font-size="27" font-weight="700" fill="#275f56">Solved One</text>
    <path d="M72 94H1128" stroke="#c4d2c5"/>
    <g fill="#162f29" font-size="48" font-weight="700">
{text_lines(titles, 72, 153, 51)}
    </g>
    <rect x="72" y="278" width="1056" height="208" rx="16" fill="#162f29"/>
    <text x="108" y="323" font-size="23" font-weight="700" fill="#b3d7c9">Current best</text>
    <g font-family="Menlo, Consolas, monospace" fill="#bcf1d7" font-size="{score_size}" font-weight="700">
{text_lines(scores, 108, score_y, score_height)}
    </g>
    <text x="72" y="532" font-size="21" font-weight="700" fill="#275f56">Holder</text>
    <g fill="#162f29" font-size="28" font-weight="700">
{text_lines(holders, 72, 569, 31)}
    </g>
    <text x="72" y="642" font-size="24" fill="#275f56">{BEAT_IT}</text>
  </g>
</svg>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="problem directory name")
    parser.add_argument("-o", "--output", type=Path, help="write to this file instead of stdout")
    args = parser.parse_args()
    record = records().get(args.slug)
    if record is None:
        parser.error(f"unknown problem: {args.slug}")
    svg = svg_card(record)
    if args.output is None:
        sys.stdout.write(svg)
    else:
        args.output.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
