# Installers: what CI proves

| Artifact | CI proves | Left to hardware |
| :--- | :--- | :--- |
| .deb amd64, arm64 | install, /api/health, refusal on Debian 12 and Ubuntu 22.04 | tray, screen, a real desktop |
| .rpm, .pkg.tar.zst | install and start on Fedora and Arch x86_64; aarch64 pacman: archive only | a real desktop |
| .exe x64, ARM64 | silent install, /api/health, uninstall | SmartScreen, a real ARM PC |
| .dmg Apple Silicon, Intel | mount, ad hoc signature, /api/health | Gatekeeper |
| phone APK (arm64, x86_64) and TV APK (ARM) | ABI, 16 KB alignment, signature, start on an x86_64 emulator | ARM devices, 32-bit TV, remote |

## Rules

glibc floor 2.38 (packaging/common/MIN_GLIBC): the build fails if binaries need more; a package Ubuntu 24.04 cannot start is never published. Announced distributions are tested ones: Ubuntu and Debian 13, Fedora, Arch, DNF 5 syntax. Inno Setup frees locks, purges old .pyd and .dll files and recreates at each install a firewall rule bound to the program, limited to local networks and VPNs. On Linux, configure-firewall open or close (ufw, firewalld) is called by the package scripts, private ranges, Tailscale and local IPv6 only; macOS has no rule.

## Toolchains

Rust is pinned in rust-toolchain.toml. Before changing AGP, Gradle, Chaquopy, Java, Rust or Python, read the official compatibility matrices, update checksums and URLs together, keep AGP and Chaquopy within Chaquopy's published range, and keep the versions pinned for Android apart from desktop constraints. Open dependency advisories and the older Android profile are reviewed before every Stable.
