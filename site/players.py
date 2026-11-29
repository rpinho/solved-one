"""Player statistics derived from the sequence of public record changes."""
from collections import Counter
from dataclasses import dataclass, field
from itertools import groupby

from leaderboard import HANDLE, discipline, ranked


@dataclass
class Player:
    handle: str
    held: list = field(default_factory=list)
    events: list = field(default_factory=list)
    families: set = field(default_factory=set)
    first_solves: int = 0
    rank: int | None = None
    medals: list = field(default_factory=list)


@dataclass(frozen=True)
class Medal:
    label: str
    rank: int
    reason: str

    @property
    def tier(self):
        return "gold" if self.rank == 1 else "silver" if self.rank <= 3 else "bronze"


def player_stats(index, history, board):
    players, firsts, latest_set = {}, {}, {}
    for event in history:
        if event.kind in ("Removed", "Holder change"):
            latest_set.pop(event.slug, None)
        if event.setter:
            player = players.setdefault(event.setter, Player(event.after["holder"]))
            player.events.append(event)
            player.families.add(discipline(event.slug, event.after))
            latest_set[event.slug] = event
            if event.slug not in firsts:
                firsts[event.slug] = event
                player.first_solves += 1
    for rank, row in ranked(board):
        player = players[row.holder.lower()]
        player.handle, player.rank = row.holder, rank
    for slug, record in index.items():
        if HANDLE.fullmatch(record["holder"]):
            players[record["holder"].lower()].held.append(slug)

    metrics = (
        ("Most records held", lambda p: len(p.held)),
        ("Most records set", lambda p: len(p.events)),
        ("Most families", lambda p: len(p.families)),
        ("First record on a problem", lambda p: p.first_solves),
    )
    for label, score in metrics:
        values = sorted((score(p) for p in players.values()), reverse=True)
        for player in players.values():
            value = score(player)
            rank = values.index(value) + 1
            if value and rank <= 10:
                detail = f"{value} ({', '.join(sorted(player.families))})" if label == "Most families" else str(value)
                player.medals.append(Medal(label, rank, f"{label}: {detail}, #{rank} of {len(players)}"))
    # Players in the same commit entered together. Handle order breaks ties
    # only for the ten Pioneer places.
    positions = {event.origin.commit: n for n, event in enumerate(history)}
    pioneers = sorted(players.values(), key=lambda p: (positions[p.events[0].origin.commit], p.handle.lower()))
    for rank, player in enumerate(pioneers[:10], 1):
        player.medals.append(Medal("Pioneer", rank, f"Pioneer: player #{rank} of {len(players)} to set a record"
                                   " (mainline commit order, then handle A–Z)"))
    return players, firsts, latest_set


def leader_change(history, since, now):
    counts = Counter()
    previous, changed = (), None
    for _, batch in groupby(history, key=lambda e: e.origin.commit):
        for event in batch:
            for delta, record in ((-1, event.before), (1, event.after)):
                if record and HANDLE.fullmatch(record["holder"]):
                    counts[record["holder"].lower()] += delta
        highest = max(counts.values(), default=0)
        leaders = tuple(sorted(k for k, n in counts.items() if highest and n == highest))
        if leaders != previous and since < event.origin.timestamp <= now:
            changed = event.origin
        previous = leaders
    return changed
