# Repositories

Every repository lives under github.com/FantasmaGlad, with a public backup copy under gitlab.com/FantasmaGlad pushed by its mirror workflow. Merged branches are deleted; main takes changes through pull requests only and refuses force pushes and deletion.

| Repository | Content | License |
| :--- | :--- | :--- |
| [Bobine](https://github.com/FantasmaGlad/Bobine) | application: backend, frontend, Android, Rust components, packaging, CI; required check ci-ok | AGPL-3.0 |
| [BobineWeb](https://github.com/FantasmaGlad/BobineWeb) | the bobine.fit website, static Vite and React pages rendered at build time; required check ci-ok | read only |
| [bobine-packages](https://github.com/FantasmaGlad/bobine-packages) | signed APT, DNF and pacman repositories on gh-pages, the packages.bobine.fit portal on main, the daily download count on the compteurs branch | read only |
| [homebrew-bobine](https://github.com/FantasmaGlad/homebrew-bobine) | Homebrew tap with the bobine cask | read only |
| [bobine-security](https://github.com/FantasmaGlad/bobine-security) | the security.bobine.fit disclosure page, its key and security.txt, checked against the copies on bobine.fit | read only |
| [bobine-collaboration](https://github.com/FantasmaGlad/bobine-collaboration) | this documentation, published at docs.bobine.fit | MIT |

Read only means the source is public for reading; no license grants reuse.

## How the pieces connect

Bobine CI builds every installer and package. A push to main publishes the canary release; a tag VX.Y.Z publishes a Stable. The same CI prepares the signed package repositories and pushes them to bobine-packages. BobineWeb reads the latest Stable and the download count at build time and rebuilds every day. homebrew-bobine updates its cask from the latest Stable every six hours or on demand. The command and API reference is generated in Bobine and copied into BobineWeb under a parity check.
