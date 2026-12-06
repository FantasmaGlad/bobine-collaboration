# Documentation map

One fact lives in one file. Before you add a fact, find the file that owns it; the others link to it.

| File | Owns |
| :--- | :--- |
| [overview.md](overview.md) | what Bobine is, how it is built, behaviors that must not break |
| [repositories.md](repositories.md) | every repository, its content and protection |
| [status.md](status.md) | state today, pending decisions, what is not verified |
| [performance.md](performance.md) | latest Stable against latest Canary, measured |
| [roadmap.md](roadmap.md) | work planned, in order |
| [decisions.md](decisions.md) | decisions in force, one line each |
| [releases/](releases/) | one page per published Stable: notes, pull requests, checks |
| [reference/](reference/) | lasting technical facts, one file per subject |

Meeting notes live in [notes/](../notes/).

There is no change log: git history and merged pull requests are the record. A finished item leaves the roadmap; what remains to test on real hardware goes to the status page.
