"""Read and display the repository's problem records."""

import json
from pathlib import Path
import re

SITE = "https://rpinho.github.io/solved-one/"
ROOT = Path(__file__).resolve().parents[1]


def natural(text):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", text)]


def records():
    files = sorted((ROOT / "problems").glob("*/best/record.json"))
    return {file.parents[1].name: json.loads(file.read_text(encoding="utf-8")) for file in files}


def holder_text(record):
    holder = record["holder"]
    status = record.get("status")
    return f"{holder} ({status})" if status else holder


def markdown_row(cells):
    return "| " + " | ".join(str(cell).replace("|", "\\|") for cell in cells) + " |"
