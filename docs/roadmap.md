# Roadmap

Work planned, in order. A finished item leaves this page.

| Order | Work |
| :--- | :--- |
| 1 | Foundation of 8.0.0: Rust server and its storage, native player on Android TV, interface shell, versioned API and the bobine command |
| 2 | Library and imports: format registry, imports from a watched folder, WebDAV, a USB drive and a phone, lossless container change and verified conversion, thumbnails, loudness |
| 3 | Outputs and broadcast: network outputs created on demand, the Wired display, one screen page with its modes, waiting screens and widgets |
| 4 | Schedule: a typical week with its exceptions, resumed after a power cut |
| 5 | Live control: output cards with a live preview, quick announcement, remote control keys, chapters, phone control through a QR code |
| 6 | Statistics: bounded event log, aggregates, charts, exports, alerts |
| 7 | Network control: DNS-SD discovery, signed webhooks, stable machine names, list of the machines, copy of a configuration |
| 8 | System: devices, audio and Bluetooth, signed updates, backups, logs, first start setup, permissions |
| 9 | Platforms: Android TV and phone shells, desktop window and tray, Raspberry Pi, webOS, Tizen, Fire TV |
| 10 | Release: identity and icons, installers, package channels, supply chain, public documentation, full benchmark on hardware |

Each step is measured on an Android TV before the next one starts. The winget pull request microsoft/winget-pkgs#472096 carries the label Needs-Author-Feedback; it is completed with 8.0.0.

## One-year horizon

Horizon: 2027, written on 2026-12-18. Nothing on this page is shipped until a release note says so.

The 7.1 line receives security fixes only: no 7.1.x release carries a feature or a bug fix. The next release is Bobine 8.0.0, a major version: its API, its command line and its data format change, as the version policy of [COLLABORATION.md](../COLLABORATION.md#versions) requires for a break.

8.0.0 starts empty. When it starts, it erases the settings, schedule and media that 7.x stored in the folders of the application, then opens its new storage; media that 7.x read from elsewhere, such as an external disk or a network share, are not touched.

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
| migration of 7.x data to 8.0.0 | 8.0.0 reads no 7.x data and erases it, as stated above |
| synchronization between machines or sites in 8.0.0 | one machine per club; a configuration can be copied to another machine |
| Apple TV in 8.0.0 | tvOS is not among the platforms of 8.0.0 |
| encryption of stored data by Bobine | Bobine stores no personal data of members and relies on the encryption of the system |
