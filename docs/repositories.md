# Repositories

Every repository lives under github.com/FantasmaGlad, with a public backup copy under gitea.com/FantasmaGlad for five of the six: the mirror workflow pushes the branches and tags, then fails if they differ from GitHub. The copy of bobine-packages holds the current tree of gh-pages without its history. bobine-security has no copy: its page is rebuilt from its source. Merged branches are deleted. main takes changes through pull requests only, requires the check ci-ok, keeps a linear history, binds administrators too and refuses force pushes and deletion. Every repository merges by squash only. ci-ok gathers every check that applies to a change, CodeQL and the workflow checks actionlint and zizmor included. The one direct push is the cask of homebrew-bobine, written to main by its update workflow with a deploy key.

| Repository | Content | License |
| :--- | :--- | :--- |
| [Bobine](https://github.com/FantasmaGlad/Bobine) | application: backend, frontend, Android, Rust components, packaging, CI | MIT |
| [BobineWeb](https://github.com/FantasmaGlad/BobineWeb) | the bobine.fit website, static Vite and React pages rendered at build time | MIT |
| [bobine-packages](https://github.com/FantasmaGlad/bobine-packages) | signed APT, DNF and pacman repositories on gh-pages, the packages.bobine.fit portal on main, the daily download count on the compteurs branch | MIT |
| [homebrew-bobine](https://github.com/FantasmaGlad/homebrew-bobine) | Homebrew tap with the bobine cask | MIT |
| [bobine-security](https://github.com/FantasmaGlad/bobine-security) | the security.bobine.fit disclosure page, its key and security.txt, checked against the copies on bobine.fit | MIT |
| [bobine-collaboration](https://github.com/FantasmaGlad/bobine-collaboration) | this documentation, published at docs.bobine.fit | MIT |

The releases of Bobine up to 7.1.0 stay under AGPL-3.0. The Bobine name and logos are not licensed: unmodified copies keep them, a modified version distributed to others carries another name, as [NOTICE.md](https://github.com/FantasmaGlad/Bobine/blob/main/docs/NOTICE.md) states.

## How the pieces connect

Bobine CI builds every installer and package. A push to main publishes the canary release; a tag VX.Y.Z publishes a Stable after approval. The same CI prepares the signed package repositories and pushes them to bobine-packages. BobineWeb reads the latest Stable and the download count at build time and rebuilds every day. homebrew-bobine updates its cask from the signed checksums of the latest Stable every six hours or on demand. BobineWeb reads the command and API reference from docs/reference of Bobine at the latest Stable tag when it builds, without a copy.
