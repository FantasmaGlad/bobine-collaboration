# Status

Last update: 2026-12-08, checked against Bobine main at 7c23ca2c.

Bobine 7.0.0 is the latest Stable, released on 2026-12-08: faster catalog and full-text search, an interface that shows known data at once, native remote and gamepad input on desktop systems, backgrounds on every output, a macOS image for Intel and a phone APK that includes x86_64. See [releases/7.0.0.md](releases/7.0.0.md). The APT, DNF and pacman repositories and the Homebrew cask serve 7.0.0, the cask for both Mac architectures. The GitLab copy of each repository is in service and holds the files of the newest Stable release. main is at 7.0.1 since the release; Canary is built on every code push and Beta on demand.

The work planned next is in [roadmap.md](roadmap.md).

## Test coverage

7.0.0 passed the test suite and CI on every installer, and its last Canary ran on a 32-bit Chromecast with Google TV on 2026-12-08. The items below were checked as stated, not on real hardware:

| Item | Checked with |
| :--- | :--- |
| native remote and gamepad input on Windows and macOS | unit tests, CI build |
| USB or IR remote on Linux | virtual uinput gamepad, udevadm test |
| physical gamepad on Android TV | none: adb injection does not create a gamepad |
| mDNS name probing between two Android devices | multicast resolution on a desktop with the same wheel |
| Android image decoding on two devices | emulator |
| native video probe timing on a TV | desktop measurement |
| TV screen kept on during a class | diagnostic shipped |
