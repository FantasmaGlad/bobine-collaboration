# Package repositories

packages.bobine.fit serves signed repositories from the gh-pages branch of bobine-packages: /debian (one suite per channel), /fedora and /arch, for two architectures each. Bobine CI prepares and publishes them.

The key is Bobine APT Repository, RSA 4096, primary fingerprint B77D 96D7 2F84 F36A CAA3 F872 9CBF 497D 829E E15A, without expiry, a subkey signs; it is published at /bobine.gpg and is distinct from the security contact key. Packages ship the key; the keyring is refreshed only where it was installed.

Valid-Until is 365 days on Stable and Beta, 30 days on Canary; a weekly workflow re-exports and re-signs the APT Release files and a daily probe checks the repositories. A rerun never publishes an older build to a channel; only a manual dispatch goes back. Old hostnames such as apt.bobine.fit redirect with 301, except /bobine.gpg, and are never presented as mirrors. The built-in updater does not use these repositories; it downloads the GitHub release asset.
