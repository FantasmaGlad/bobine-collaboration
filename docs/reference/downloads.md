# Download count

One daily count, produced by bobine-packages on its compteurs branch and served as static JSON at bobine.fit/api/downloads.json. Bobine itself sends no telemetry: only GitHub release counters and aggregated request counts of packages.bobine.fit are used.

| Source | Rule |
| :--- | :--- |
| signed repositories | GET requests answered 200 on the bobine package files of APT, DNF and pacman, signatures excluded; HEAD requests of the daily probe do not count |
| redirected channels | GET requests answered 302 on packages.bobine.fit/dl/site, /dl/homebrew and /dl/script, reported per channel without being counted twice |
| GitHub releases | published releases only; program files (installers, packages, APKs) in github.total, every asset in github.all_files; a monotonic record keeps the counts of a deleted release |
| totals | total = github.total + repositories, programs only; raw = github.all_files + repositories; bobine.fit and the README badge show total |

The count runs at 02:23 UTC; BobineWeb rebuilds at 04:17 UTC and validates the file against its schema before publishing it.
