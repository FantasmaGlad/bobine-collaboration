# Status

Last update: 2026-12-08, checked against Bobine main at bad003ce.

Bobine 7.0.0 is the latest Stable, released on 2026-12-08: faster catalog and full-text search, an interface that shows known data at once, native remote and gamepad input on desktop systems, backgrounds on every output, a macOS image for Intel and a phone APK that includes x86_64. It passed the test suite and CI on every installer, and its last Canary ran on a 32-bit Chromecast with Google TV; it was not validated in full on real hardware. See [releases/7.0.0.md](releases/7.0.0.md). The APT, DNF and pacman repositories and the Homebrew cask serve 7.0.0, the cask for both Mac architectures; the GitLab copies of every repository are in service. main stays at 7.0.0 until the next version is opened; Canary is built on every code push and Beta on demand.

The work planned next is in [roadmap.md](roadmap.md).

## Open questions

Windows Authenticode and macOS Developer ID signing: later. The winget pull request opened for 6.0.0 still waits at Microsoft; the 7.0.0 manifests are attached to the release.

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
