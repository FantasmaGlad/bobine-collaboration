# Governance

Bobine has one decision maker: the license holder, FantasmaGlad on GitHub. This page states how a decision is made, how a change is accepted, and who holds each role. It applies to the six repositories listed in [repositories.md](repositories.md).

## Model

Anyone may read the project, open an issue or propose a pull request. The license holder decides what is accepted, what is published and when. The rules every change follows are in [COLLABORATION.md](../COLLABORATION.md); the way to propose a change is in [CONTRIBUTING.md](../CONTRIBUTING.md).

## Decisions

A proposal starts as an issue in the repository it concerns, with the problem and the options. The license holder answers in the issue and records there the rule chosen, the options set aside and the reason. A decision that changes a rule of COLLABORATION.md or this page lands through a pull request to this repository.

The changes that always need the approval of the license holder are listed in [COLLABORATION.md](../COLLABORATION.md#versions), section Versions.

## Pull requests

Every change reaches main through a pull request, with the one exception named in [repositories.md](repositories.md), which also describes the protection of main, the required check ci-ok and the merge method. No second approval is required, because one account has write access. A pull request from another person gets its answer in its conversation; one that is not accepted is closed with the reason.

## Releases

From V7.1.1 on, a Stable release of Bobine is published from an annotated tag VX.Y.Z signed with the key published at [security.bobine.fit](https://security.bobine.fit); the tags V7.0.0 and V7.1.0 are lightweight tags. A repository rule lets only an administrator create, move or delete a V tag. Before any publication, CI checks that the tag verifies against the key in docs/security of Bobine, that its commit is on main and that it matches the VERSION file of that commit (scripts/ci/verify-release-tag.py). The publication then waits for the approval of the license holder in the stable-release environment, which accepts main and V tags only.

## Roles

| Role | Responsibility | Held by |
| :--- | :--- | :--- |
| project lead | scope, rules, roadmap, acceptance of pull requests | license holder |
| release publisher | signs Stable tags, approves their publication | license holder |
| security contact | private reports, fixes and advisories, as in [SECURITY.md](../SECURITY.md) | license holder |
| conduct contact | reports and enforcement of the [code of conduct](../CODE_OF_CONDUCT.md) | license holder |
| administrator | settings of the six repositories and their Gitea copies, the bobine.fit domain and its DNS, the signing keys | license holder |

The GitHub account FantasmaGlad is the only account with write or administration access to the six repositories. CI jobs reach the package signing key and the Android signing key only through the package-signing and android-signing environments, which accept main and V tags only. Dependabot opens pull requests for dependency updates; they follow the same check as any other pull request.

## Access

An account receives write access only after the license holder has reviewed its past contributions, confirmed who holds it and had it confirm that two-factor authentication is on. It receives the lowest role that the work needs. Access is removed when the work ends.

## Secrets

The signing keys, the deploy keys and the backup copy tokens used by CI live in GitHub environments that accept main and V tags only. The other tokens are GitHub secrets, which a pull request from a fork never receives. No secret is stored in a repository, and push protection refuses a known secret pattern. The license holder is the only person who can change a secret.

A secret is replaced at once when it may have been exposed, and when a person or a service that held it loses its access. A token expires after one year at most. An OpenPGP key is renewed or replaced before its expiry date, and the change is listed in the key history of [SECURITY.md](https://github.com/FantasmaGlad/Bobine/blob/main/docs/SECURITY.md#key-history). The Android signing key is replaced only after an exposure, because installed copies check updates against it.

## Bus factor

The bus factor of the project is 1: one person writes, merges and releases the code.

## Continuity

A written procedure describes how to take over the project. A trusted person keeps it offline, together with the access and the keys it calls for, and uses it only if the license holder can no longer maintain the project. It covers the issues, the acceptance of changes and the publication of releases.

## Changes to this page

This page changes through a pull request to this repository, like any other document.
