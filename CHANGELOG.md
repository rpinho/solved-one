# Changelog

## 2026-11-29

- Software records reopen. Each sample runs in a fresh offline container with a fresh seed, the host measures the duration from seed release to exit and hashes the output bytes, and a copy of the current best is refused before timing. A submission must beat the current best by more than 5% in at least 10 of 11 paired blocks; in 18 identical-code trials on the hosted runner, the tenth-best block ratio was at most 0.997×. The twelve patches that were accepted on 2026-11-28 are now permanent controls, and all twelve are refused.

## 2026-11-28

- Software records are paused. A red-team run found benchmark-aware patches that the speed check accepted: caching across timed calls, a background thread started at import, a hardcoded output for the fixed workload, and a patched timer. The fix runs each timed call in a fresh process, keeps the timer out of the candidate's reach and randomises the workload per check. Software PRs are refused until that fix passes on hosted CI. Math, physics and biology problems are not affected.
