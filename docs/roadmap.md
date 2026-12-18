# Roadmap

Work planned, in order. A finished item leaves this page.

| Order | Work |
| :--- | :--- |
| 1 | Interface and experience redesign: icons, logo, screens |
| 2 | Faster pages: the screens that still refresh on a timer refresh on a server push or when the tab becomes visible; links prefetch on hover |
| 3 | Field reports: video conversion on Android TV, USB drives on Android TV, sound and picture offset on a TV built into the television |
| 4 | Channels: winget (pull request microsoft/winget-pkgs#472096, under review), AUR, a study of Termux and Crostini |
| 5 | Signed installers: Windows Authenticode and macOS Developer ID |

## One-year horizon

Horizon: 2027, written on 2026-12-18. Nothing on this page is shipped until a release note says so.

The 7.1 line receives security fixes only: no 7.1.x release carries a feature or a bug fix. The next release is Bobine 8.0.0, a major version: its API, its command line and its data format change, as the version policy of [COLLABORATION.md](../COLLABORATION.md#versions) requires for a break.

| Area | Planned for 8.0.0 |
| :--- | :--- |
| server | Rust on axum and tokio replaces the Python backend on every platform, Android included, with SQLite |
| interface | rebuilt with Solid and Vite; one interface driven by remote control and gamepad on a TV, by mouse and touch elsewhere; WCAG 2.2 AA |
| API and command | versioned API under /api/v1 described by OpenAPI, server-sent events, signed webhooks to the local network, cursor pagination; bobine as a standalone HTTP client |
| outputs | one Wired output and network outputs created on demand, in place of three fixed outputs |
| storage | a new storage format, with writes that survive a power cut and verified backups |
| platforms | Android TV with a native player (Media3 ExoPlayer), Android phones, Linux, Windows, macOS, a Raspberry Pi image, webOS, Tizen and Fire TV |
| languages | English at release, other languages as importable language packs |
| supply chain | the OpenSSF Best Practices Gold criteria that a one-person project can meet, SLSA Build Level 3 provenance and an SBOM with each release |

## Out of scope

| Not planned | Reason |
| :--- | :--- |
| user accounts, roles or profiles | one role and one interface for everyone on the local network; see the [threat model](reference/threat-model.md) |
| telemetry | nothing leaves the machine but the update check, enforced by a test |
| HTTPS on the local network | no certificate authority issues a certificate for a local address; the server stays on plain HTTP inside its trust model |
| migration of 7.x data to 8.0.0 | 8.0.0 starts with an empty library and its new storage format |
| synchronization between machines or sites in 8.0.0 | one machine per club; a configuration can be copied to another machine |
| Apple TV in 8.0.0 | tvOS is not among the platforms of 8.0.0 |
| encryption of stored data by Bobine | Bobine stores no personal data of members and relies on the encryption of the system |
