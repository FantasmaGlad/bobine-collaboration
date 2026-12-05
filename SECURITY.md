# Security

Bobine drives the screens and sound of a room and runs a server on the local network: a flaw can expose the host or take over what the room shows. This policy covers every Bobine repository and service.

## Report a vulnerability

Report it privately, never in a public issue, a pull request or a discussion: through a GitHub private report on the affected repository, for example [Bobine](https://github.com/FantasmaGlad/Bobine/security/advisories/new), or by an encrypted mail to security@bobine.fit.

Fetch the key and check its fingerprint before encrypting:

```bash
gpg --locate-keys security@bobine.fit
gpg --fingerprint security@bobine.fit
```

`23CA D324 C507 FB0F 97E6  AECA 6E4C 020E F8BD FEB2`

The same key is published at [security.bobine.fit](https://security.bobine.fit) and named by the signed [security.txt](https://bobine.fit/.well-known/security.txt) (RFC 9116).

## What to include

The version and channel of Bobine, the system and its version, the steps to reproduce, the effect, and what you expected instead. Never send media, logs or configuration that hold personal data.

## What happens next

The goals are an acknowledgment within 7 days and disclosure with the fix within 90 days by default. They are goals, not promises: the project has a single maintainer. You are told when the fix is released and credited in the advisory unless you ask not to be.

## Scope

The latest Stable release and the canary channel of Bobine (desktop, Android, Android TV, installers, the bobine command), the package repositories at packages.bobine.fit, the websites bobine.fit and security.bobine.fit, the Homebrew tap, the signing chain, and the workflows of every repository with their secrets.

Bobine trusts the local network and has no user accounts. Reaching its API from outside the private networks, getting local screen rights through a proxy, or a cross-origin write or WebSocket are in scope.

Out of scope: older releases, third-party services, social engineering, physical access, denial of service, mass scans, and findings with no demonstrated effect.

## Good faith

Good-faith research is welcome. Test only on installations you own. Do not access, change or delete data that is not yours, and stop at the first proof of a flaw. Research that follows these rules will not be pursued.

## This repository

This repository is public documentation. It never holds a secret, a password, a token, a private key, a local path of a contributor's machine or personal data. If you find one, report it privately as above: it is revoked first, then removed from the history.
