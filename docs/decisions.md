# Decisions

Decisions in force, by subject, one line each, with what was set aside. A replaced decision leaves this page.

## Security and network

| Decision | Set aside |
| :--- | :--- |
| Trusted local network: no PIN, session or pairing; command line without a token; writes from the same origin, host checked | PIN, command line token |
| Trusted Wi-Fi: any client address of the local networks is accepted, VPN included; another origin is refused | private ranges only |
| bobine.local without a port: a port 80 listener in the process on Windows and macOS, not on Linux or Android | system NAT |
| Wi-Fi left to the native system settings | managing Wi-Fi from Bobine |
| Zero telemetry; NTP kept | turning NTP off |

## Playback and outputs

| Decision | Set aside |
| :--- | :--- |
| Three fixed isolated outputs (Wired, Network 1, Network 2), one active mode each (classes, cinema, signage, radio; coach on Wired only), one radio per output; /api/outputs, bobine output, /screen/?output= | a separate radio, video and radio at once |
| Signage plays in the web engine (preload, double buffer); conversion at import (WebP or PNG, MP4) | a native Rust player |
| Visuals apart from coach backgrounds, on one core (app/media_assets/): /api/backgrounds and /api/visuals | visuals inside coach backgrounds |
| Timeline preview from a background JPEG mosaic (storyboard on key frames, one tile per 10 s at least, 240 at most); double press left or right jumps chapters | a second decoding player |
| Cinema: title and description without a frame at the top left; themes without gradients | centered frame, gradients |
| Class recovery from ScheduledLaunch and the last missed occurrence | a persistent APScheduler job store |
| Media work in lanes: one heavy lane (encoding, already multi-core), light lanes clamp(cores/2, 1, 4); order: requested import, then web version, then background work | one worker, every core |

## Interface

| Decision | Set aside |
| :--- | :--- |
| No Service Worker: memory cache and client navigation | Service Worker, inactive over plain HTTP on an IP |
| Language set in Settings, applied at start | hot reload |
| Simplified interface mode (hides coach, metrics, logs), in JSON and command line too | a separate light build |
| System tray on Windows, macOS and Linux: quick actions with API and command parity, icon without background | a reduced menu |
| Favicon and web manifest per channel; right-click shortcuts from one list (app/quick_actions.py) | a favicon per screen |
| Devices page lists devices only (audio, Bluetooth); sound, mixing and equalizer live in Settings, Sound | a Sound view under Devices |
| Settings as a tree on the right (General, Playback, System); no delay between two classes by default | tabs, a tree on the left |

## Platforms and packaging

| Decision | Set aside |
| :--- | :--- |
| Android Wi-Fi lock WIFI_MODE_FULL_LOW_LATENCY | HIGH_PERF |
| AVIF and HEIC without a new dependency: ffmpeg 7.1 or later on desktop, ImageDecoder on Android | pillow-heif |
| Updates: none scheduled on Android and TV; macOS checks codesign --verify --deep --strict, then installs through an administrator prompt | silent rsync |
| Android without Pillow: ImageDecoder, Bitmap.compress, Canvas, ffmpeg for TIFF, TGA, PCX, PNM, QOI, SGI, DDS, JPEG 2000; ICNS and DIB refused; APNG shown still | Pillow wheels built by the project |
| zeroconf on Android as a pure wheel built by Gradle from a SHA-256 checked source archive | staying on 0.39.4 |

## Data and API

| Decision | Set aside |
| :--- | :--- |
| Archive extraction without a size cap; .7z only if a wheel exists on every profile | a cap, a partial native reader |
| Full JSON export and import per family (command line, API, interface); machine settings apart | a single file |
| Parity of interface, command line and API; an external client uses HTTP without Origin | |
| Errors as {code, message}; bobine exits 2 on invalid input, 4 on a refused state, 5 on not found | |
| Lists: optional limit and offset, total in X-Total-Count | an enveloped response |
| Playback and radio states as open models with a typed state | strict typing of every field |
| Command line declared as data; reference exported and copied under a parity check | hand-written subcommands |

## Releases and repositories

| Decision | Set aside |
| :--- | :--- |
| Versions X.Y.Z under the OpenSSL policy, never going back; title Bobine X.Y.Z (YYYY-MM-DD) set by CI, tags and packages without date | a date in the number, restarting at 1.0.0 |
| bobine-packages, BobineWeb and homebrew-bobine published for reading only | AGPL |
| Minimal bobine.fit in French and English: home, commands, API, legal, privacy, install.ps1; GitHub and GitLab marks in header and footer | blog, extra documentation |
| A public GitLab backup copy per repository (branches, tags, releases), pushed from GitHub Actions, named on one line at the top of each README | a GitLab runner, a paid pull mirror |
| Pull requests run targeted Linux checks; main builds everything (Canary) | macOS and Windows outside main |
| Commits, pull request titles and branches in English | French |

## Engineering

| Decision | Set aside |
| :--- | :--- |
| One Uvicorn process and SQLite; a Rust backend only if measurements justify it | separate services, Redis |
| Domain packages without compatibility facades | re-exports |
