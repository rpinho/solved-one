# Changelog

## 2026-11-28

- Software records are paused. A red-team run found benchmark-aware patches that the speed check accepted: caching across timed calls, a background thread started at import, a hardcoded output for the fixed workload, and a patched timer. The fix runs each timed call in a fresh process, keeps the timer out of the candidate's reach and randomises the workload per check. Software PRs are refused until that fix passes on hosted CI. Math, physics and biology problems are not affected.
