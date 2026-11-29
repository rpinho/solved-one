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
    pr: str = ""

    @property
    def day(self):
        return datetime.fromtimestamp(self.timestamp, timezone.utc).date().isoformat()


def record_blobs(root, oids):
    """Read the small record JSON blobs in one Git process."""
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
        identities[oid.decode()] = data
        pos += int(size) + 1
    return identities


# This migration explicitly corrected legacy holder labels, including literature
# credits. Apply its per-problem mappings backwards, never infer a login from a name.
CREDIT_MIGRATION = "d6878cf71320afe532737654372ed08a07cc3529"


@dataclass(frozen=True)
class Event:
    slug: str
    origin: Origin
    before: dict | None
    after: dict | None
    kind: str

    @property
    def record(self):
        return self.after or self.before

    @property
    def setter(self):
        if self.after and self.kind in ("New record", "Holder change", "New witness"):
            holder = self.after["holder"]
            if HANDLE.fullmatch(holder):
                return holder.lower()
        return None


def change_kind(before, after):
    if after is None:
        return "Removed"
    if before is None:
        return "Opened" if open_problem(after) else "New record"
    if before["holder"].casefold() != after["holder"].casefold():
        return "Holder change"
    if len(after.get("improvements", [])) > len(before.get("improvements", [])):
        return "New record"
    if before.get("active") != after.get("active"):
        if before.get("active") and after.get("active"):
            return "New witness"
        return "Certificate change"
    if before["value"] != after["value"]:
        return "Score update"
    return None


def record_history(root=ROOT):
    """Mainline transitions in commit order, including retired problems."""
    shallow = subprocess.check_output(["git", "rev-parse", "--is-shallow-repository"],
                                      cwd=root, text=True).strip()
    if shallow == "true":
        raise ValueError("record dates require full Git history (git fetch --unshallow)")
    log = subprocess.check_output([
        "git", "log", "--first-parent", "--reverse", "--raw", "--no-abbrev", "--no-renames",
        "--format=@%H%x09%ct%x09%s%x09%(trailers:key=Verification-run,valueonly,separator=%x2c)", "--",
        "problems/*/best/record.json",
    ], cwd=root, text=True)
    changes, oids = [], set()
    for line in log.splitlines():
        if line.startswith("@"):
            sha, timestamp, subject, run = line[1:].split("\t", 3)
            pr = re.fullmatch(r"Record verified submission from PR #([0-9]+)", subject)
            origin = Origin(sha, int(timestamp), run if run.isdecimal() else "", pr[1] if pr else "")
        elif line.startswith(":"):
            raw, path = line.split("\t")
            _, _, before, after, _ = raw.split()
            changes.append((path.split("/")[1], before, after, origin))
            oids.update(oid for oid in (before, after) if oid.strip("0"))
    blobs = record_blobs(root, oids)
    aliases = {}
    for slug, old, new, origin in changes:
        if origin.commit == CREDIT_MIGRATION and old in blobs and new in blobs:
            aliases[slug, blobs[old]["holder"]] = blobs[new]["holder"]
    events = []
    before_migration = True
    for slug, old, new, origin in changes:
        before, after = blobs.get(old), blobs.get(new)
        if before_migration or origin.commit == CREDIT_MIGRATION:
            if before:
                before = dict(before, holder=aliases.get((slug, before["holder"]), before["holder"]))
            if origin.commit == CREDIT_MIGRATION:
                before_migration = False
            elif after:
                after = dict(after, holder=aliases.get((slug, after["holder"]), after["holder"]))
        kind = change_kind(before, after)
        if kind:
            events.append(Event(slug, origin, before, after, kind))
    return events


def current_origins(events):
    result = {}
    for event in events:
        if event.after is None:
            result.pop(event.slug, None)
        else:
            result[event.slug] = event.origin
    return result


def record_origins(root=ROOT):
    return current_origins(record_history(root))


def agent_credit(record):
    if record.get("agent_model_self_reported") is True:
        return " · ".join(record[key] for key in ("agent", "model") if record.get(key))
    return ""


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
        credit = agent_credit(record)
        rows.append(Standing(record["holder"], len(slugs), latest, credit))
    return sorted(rows, key=lambda row: (-row.held, row.holder.lower()))


def ranked(rows):
    previous = None
    for index, row in enumerate(rows, 1):
        if row.held != previous:
            rank = index
            previous = row.held
        yield rank, row
