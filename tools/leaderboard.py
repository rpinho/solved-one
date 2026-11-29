"""Read current standings and the Git provenance of each incumbent."""
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import re
import subprocess

from problem_records import ROOT

REPO = "https://github.com/rpinho/solved-one"
FAMILY_NAMES = ("math", "physics", "biology", "software")
HANDLE = re.compile(r"@[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?")


def discipline(slug, record):
    if record["extension"] == "patch":
        return "software"
    prefix = slug.partition("-")[0]
    return prefix if prefix in ("physics", "biology") else "math"


def open_problem(record):
    return record["holder"].startswith("Open (")


@dataclass(frozen=True)
class Origin:
    commit: str
    timestamp: int
    run_id: str = ""

    @property
    def day(self):
        return datetime.fromtimestamp(self.timestamp, timezone.utc).date().isoformat()


def record_identities(root, oids):
    """Read each historical blob once, ignoring edits to descriptive metadata."""
    output = subprocess.check_output(["git", "cat-file", "--batch"], cwd=root,
                                     input="".join(oid + "\n" for oid in sorted(oids)).encode())
    identities = {}
    pos = 0
    while pos < len(output):
        end = output.index(b"\n", pos)
        oid, kind, size = output[pos:end].split()
        if kind != b"blob":
            raise ValueError(f"missing record blob {oid.decode()}")
        pos = end + 1
        data = json.loads(output[pos:pos + int(size)])
        identities[oid.decode()] = tuple(data.get(k) for k in ("holder", "value", "active"))
        pos += int(size) + 1
    return identities


def record_origins(root=ROOT):
    """Walk main in commit order, retaining the last actual change of incumbent."""
    shallow = subprocess.check_output(["git", "rev-parse", "--is-shallow-repository"],
                                      cwd=root, text=True).strip()
    if shallow == "true":
        raise ValueError("record dates require full Git history (git fetch --unshallow)")
    log = subprocess.check_output([
        "git", "log", "--first-parent", "--reverse", "--raw", "--no-abbrev", "--no-renames",
        "--format=@%H %ct %(trailers:key=Verification-run,valueonly)", "--",
        "problems/*/best/record.json",
    ], cwd=root, text=True)
    changes, oids = [], set()
    for line in log.splitlines():
        if line.startswith("@"):
            sha, timestamp, *run = line[1:].split()
            run_id = run[0] if len(run) == 1 and re.fullmatch(r"[0-9]+", run[0]) else ""
            origin = Origin(sha, int(timestamp), run_id)
        elif line.startswith(":"):
            raw, path = line.split("\t")
            _, _, before, after, status = raw.split()
            if status != "D":
                changes.append((path.split("/")[1], before, after, origin))
                oids.add(after)
                if status != "A":
                    oids.add(before)
    identities = record_identities(root, oids)
    result = {}
    for slug, before, after, origin in changes:
        if identities.get(before) != identities[after]:
            result[slug] = origin
    return result


@dataclass(frozen=True)
class Standing:
    holder: str
    held: int
    latest: str
    credit: str


def standings(records, origins):
    held = defaultdict(list)
    for slug, record in records.items():
        if HANDLE.fullmatch(record["holder"]):
            held[record["holder"].lower()].append(slug)
    rows = []
    for slugs in held.values():
        latest = min(slugs, key=lambda slug: (-origins[slug].timestamp, slug))
        record = records[latest]
        credit = ""
        if record.get("agent_model_self_reported") is True:
            credit = " · ".join(record[key] for key in ("agent", "model") if record.get(key))
        rows.append(Standing(record["holder"], len(slugs), latest, credit))
    return sorted(rows, key=lambda row: (-row.held, row.holder.lower()))


def ranked(rows):
    previous = None
    for index, row in enumerate(rows, 1):
        if row.held != previous:
            rank = index
            previous = row.held
        yield rank, row
