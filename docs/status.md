# Status

Last update: 2026-12-06, checked against Bobine main at 39e7caad.

Bobine 6.0.0 is the latest Stable, released on 2026-11-29: three isolated outputs with the radio as a mode of each, visuals, timeline previews. It passed the test suite and an isolated test server; it was not validated in full on real hardware. See [releases/6.0.0.md](releases/6.0.0.md). main is at 7.0.0 and publishes Beta on demand and Canary on every code push; 6.0.1 was never published. Since 2026-12-06 the Canary also carries a macOS installer for Intel and a phone APK that includes x86_64, both checked by the maintainer on an Intel Mac and an x86 Chromebook; their download links join the README at the next Stable. The APT, DNF and pacman repositories and the Homebrew cask serve 6.0.0; the GitLab copies of every repository are in service.

The work planned next is in [roadmap.md](roadmap.md).

## Breaking changes waiting for 7.0.0

A resumed upload that conflicts (409) answers {"detail": {"code": "offset_mismatch", "message", "offset", "size"}} instead of offset at the root. The WebSocket event command_rejected carries code and message instead of reason. Two radio windows of the same output can no longer overlap (409 schedule_overlap, configuration import refused). The default wait between two classes goes from 10 s in 6.0.0 to 0 s. /openapi.json, /docs and /redoc are gone: GET /api/reference and bobine reference describe the routes and commands of the running version. The radio state no longer carries order: queue_length, next_track and GET /api/outputs/{id}/radio/queue replace it. Answers no longer return storage paths: file_name replaces file_path.

## Open questions

Windows Authenticode and macOS Developer ID signing: later. The winget pull request for 6.0.0 still waits at Microsoft.

## Not verified on real hardware

| Item | Checked so far |
| :--- | :--- |
| native remote and gamepad input on Windows and macOS | unit tests, CI build |
| USB or IR remote on Linux | virtual uinput gamepad, udevadm test |
| physical gamepad on Android TV | none: adb injection does not create a gamepad |
| mDNS name probing between two Android devices | multicast resolution on a desktop with the same wheel |
| Android image decoding on two devices | emulator |
| native video probe timing on a TV | desktop measurement |
| TV screen kept on during a class | diagnostic shipped |

## Known defects

The library watcher emits library_change without notify_library: timeline previews of a file added to a watched folder wait for the next restart.
