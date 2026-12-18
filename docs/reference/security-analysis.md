# Security analysis

This page states which software composition analysis (SCA) and static analysis (SAST) run on the Bobine repository, when they run, and what a finding blocks. It describes .github/workflows/ci.yml on main of Bobine.

## When the checks run

A pull request runs the jobs that apply to the files it changes; a push to main, a V tag and a manual run run every job. A change limited to Markdown files, docs/ and LICENSE runs none. The job ci-ok gathers the results: a pull request merges only when ci-ok passes, and the jobs that publish a Stable, Beta or Canary release start only after ci-ok passes.

## Software composition analysis

The job dependency-audit runs when a pull request touches the server, the frontend, the Rust components or the packaging, on every push to main that changes code, and on every V tag.

| Tool | What it reads | What fails the check |
| :--- | :--- | :--- |
| pip-audit | Python dependencies of the server (backend/constraints-desktop.txt) and of Android (android/app/requirements.txt) | a known vulnerability, at any severity |
| npm audit | production dependencies of the frontend | an advisory of low severity or above (--audit-level=low) |
| cargo audit | native/Cargo.lock | a RustSec vulnerability advisory |
| cargo deny | native/Cargo.lock and the crate manifests | an advisory, a yanked or unmaintained crate, a license outside the allow list of native/deny.toml, a registry or git source not declared |

A finding is resolved by updating or replacing the dependency. When neither is possible, native/deny.toml records an exception with the advisory, its date and its reason. The licenses of the libraries bundled into the media component are checked by scripts/ci/check-media-licenses.py in the media component job.

Dependabot opens update pull requests every week for npm, pip, Cargo, Gradle, GitHub Actions and the Rust toolchain, seven days after a version is published, and security update pull requests when an advisory names a dependency. Its pull requests pass ci-ok like any other.

## Static analysis

| Tool | What it reads | What fails the check |
| :--- | :--- | :--- |
| CodeQL, query suite security-and-quality | GitHub Actions, Python, JavaScript and TypeScript, Rust, Kotlin and Java: the languages a pull request touches, every language on main and on V tags | an analysis that does not complete |
| actionlint and zizmor | workflows and actions under .github: on a pull request that touches .github, on main and on V tags | any finding |
| ruff | Python sources | a finding of the rules F, RUF100, PGH003 and PGH004 |
| tsc and ESLint | frontend sources | a type error or a lint error |
| clippy and rustfmt | Rust components | a clippy warning (-D warnings), a formatting change |
| backend/tests/policy/test_code_policy.py | every tracked source file | a forbidden construct, as listed in the Security section of [COLLABORATION.md](../../COLLABORATION.md#security) |

CodeQL findings go to the code scanning view of the repository and do not fail the check. A CodeQL alert is resolved by a fix in the code, or dismissed in that view with its reason.

## Other checks

OpenSSF Scorecard runs every week on the repository settings and workflows (.github/workflows/scorecard.yml); its results go to code scanning and to the public Scorecard API, and block nothing. Secret scanning with push protection refuses a push that contains a known secret pattern. As a dynamic analysis, the job media-fuzz runs each fuzz target of the Rust media readers for 30 s whenever the media component changes; a crash fails ci-ok.

## Other repositories

BobineWeb, bobine-packages, homebrew-bobine, bobine-security and bobine-collaboration run their own checks under the same ci-ok rule; see [repositories.md](../repositories.md).
