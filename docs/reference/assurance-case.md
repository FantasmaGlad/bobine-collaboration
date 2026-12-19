# Assurance case

This page argues that Bobine 7.1.0 meets its security requirements, and names the evidence behind each step: a file of the Bobine repository, a test, or a CI job. The assets, the trust model and what lies outside it are in the [threat model](threat-model.md); this page builds on it without repeating it.

## Claim

Installed from a signed release and used on its local network, Bobine 7.1.0 serves no client outside the private networks, accepts no write from a page of another origin, writes nothing outside its data folders, runs no process on an unchecked input, and installs no update whose signature or digest fails.

## Trust boundaries

| Boundary | Control | Evidence |
| :--- | :--- | :--- |
| network | api/network_guard.py, the outermost middleware, refuses HTTP and WebSocket clients outside the private networks, relayed public clients included, unless BOBINE_ALLOWED_NETWORKS names them | backend/tests/network/test_network_guard.py |
| browser origin | api/origin_guard.py refuses untrusted host names, which defeats DNS rebinding, and refuses writes and WebSockets from another origin | backend/tests/api/test_origin_guard.py |
| request body | api/body_guard.py bounds a file upload by the free disk space and any other body by 16 MiB, before reading past the bound | backend/tests/api/test_body_guard.py |
| archives | members that leave the target folder, absolute paths, links and special files are refused before any write | backend/tests/imports/test_archive_safety.py |
| file system | paths resolve under their root; symbolic links are not followed out of it | backend/tests/storage/test_storage_paths.py |
| processes | argument lists, binaries from known folders with a logged search path fallback, timeouts | backend/tests/process/test_system_binaries.py, backend/tests/policy/test_subprocess_timeouts.py |
| media files | the Rust media component reads metadata in its own process over a bounded line protocol | CI job media-fuzz: nine fuzz targets, 30 s each |
| Android WebView | the BobineNative bridge acts only while the page comes from the local server | android/app/src/test/java/com/bobine/app/network/BackendEndpointTest.kt |
| updates | on Linux, Windows and macOS, a package installs only if its SHA-256 is listed in the SHA256SUMS of its release and that list verifies against the release key embedded in the application; Android rules are in the threat model | backend/tests/updates/signature/ |
| publication | covered by the publication row of the [threat model](threat-model.md) | .github/workflows/ci.yml |

## Secure design principles

| Principle | Application in Bobine |
| :--- | :--- |
| economy of mechanism | one server process; no accounts, sessions or passwords to store or check |
| fail-safe defaults | a client outside the private networks is refused unless named; a configuration import is a dry run unless confirmed; an update is cancelled at the first failed check |
| complete mediation | every HTTP and WebSocket request passes the network guard first (test_guard_is_outermost_middleware) and the origin guard |
| open design | source under AGPL-3.0; threat model, keys and fingerprints published; no protection depends on a hidden design |
| separation of privilege | a Stable release needs a signed tag that CI verifies and a separate approval in the stable-release environment |
| least privilege | on Linux the server runs as a systemd user service of the session; workflows read only by default and get write permissions per job; signing keys sit in environments limited to main and V tags |
| least common mechanism | each Rust component and each ffmpeg call runs in its own child process |
| psychological acceptability | the protections are on by default and need no setting |

## Common weaknesses

The rows cover the weaknesses of the [CWE Top 25](https://cwe.mitre.org/top25/) that apply to Bobine. Tests live under backend/tests of the Bobine repository.

| Weakness | Countermeasure | Evidence |
| :--- | :--- | :--- |
| CWE-79 | React escapes rendered text; dangerouslySetInnerHTML and innerHTML only with constants; Content-Security-Policy on every response | policy/test_code_policy.py, api/test_security_headers.py |
| CWE-352 | writes and WebSockets from a page of another origin are refused; untrusted host names are refused | api/test_origin_guard.py |
| CWE-78, CWE-77 | processes take argument lists; where an interpreter runs, Bobine writes its script: on Linux, pkexec runs a constant sh script that receives the command as positional arguments; on macOS, osascript runs do shell script on the command quoted by shlex.join; on Windows, PowerShell and cmd.exe run constant queries or a script file filled with paths Bobine computes | policy/test_code_policy.py refuses shell=True, os.system, os.popen and an sh, bash or cmd call with -c or /c, except the pkexec script of linux_desktop.py |
| CWE-89 | queries through SQLAlchemy with bound parameters; SQL built from strings refused, except schema identifiers | policy/test_code_policy.py |
| CWE-306, CWE-287, CWE-288 | no account by design; access is bounded by network position, and every request path passes the same guards | network/test_network_guard.py, api/test_origin_guard.py |
| CWE-284, CWE-862, CWE-863 | local screen rights only for a direct request without relay headers | network/test_network_guard.py |
| CWE-94, CWE-502 | eval, exec, new Function, pickle, marshal and unsafe YAML loading refused | policy/test_code_policy.py |
| CWE-22 | paths resolved under their root, archive traversal refused | storage/test_storage_paths.py, imports/test_archive_safety.py |
| CWE-416, CWE-787, CWE-122, CWE-121, CWE-125 | Python, TypeScript, Kotlin and Rust only; unsafe Rust only with a SAFETY comment; media readers fuzzed | policy/test_code_policy.py, CI job media-fuzz |
| CWE-20 | bounds and shared lists in api/contract.py; bodies bounded; malformed identifiers and times refused | api/test_body_guard.py, api/test_row_id_range.py |
| CWE-918 | no route takes a URL; the server calls only the GitHub API of the repository and the release files it names | policy/test_no_telemetry.py, docs/reference/api.json |
| CWE-434 | uploads only on upload routes; a file the media probe cannot read is refused; media are never executed | api/test_body_guard.py, imports/test_unreadable_media_import.py |
| CWE-269 | on Linux the server runs with the rights of the session user; a step that needs more rights runs through pkexec, which asks the user to authenticate, with its command passed as positional arguments to a constant sh script | packaging/linux/bobine.service, backend/app/host/deployment_profiles/linux_desktop.py |
| CWE-200 | errors return a code and a message, without internal paths or traces | api/test_error_redaction.py |
| CWE-693 | guards tested against the assembled application, not only alone | network/test_network_guard.py, api/test_origin_guard.py |

## Plain HTTP on the local network

Bobine serves its interface and API over plain HTTP on the local network, without TLS. Public certificate authorities issue no certificate for a private IP address or a .local name, as the Baseline Requirements of the CA/Browser Forum forbid it, and a television or a kiosk browser trusts no other authority unless a root certificate is installed on each of them.

Three alternatives were set aside. A self-signed certificate makes every screen show a warning, and accepting it teaches people to accept any warning. A local certificate authority needs its root installed on every device. A public name under bobine.fit with a certificate for each machine needs Internet access and a DNS entry per machine, against an offline-first design.

The risk is that a device on the same local network reads the traffic or changes it in transit. These measures bound it. No credential or secret crosses the network, because Bobine has no accounts or passwords. A device that can send requests on the local network can already drive Bobine, inside the trust model, so encryption without authentication would not reduce that exposure. Clients outside the private networks are refused, DNS rebinding and cross-origin writes are refused, and the installers restrict their firewall rules to private networks. Updates do not rely on the local transport: Bobine fetches them over HTTPS with certificate verification, which test_code_policy.py keeps on, and installs them only after the checks of the updates row above.

## Limits

This argument rests on the tests and CI jobs it names; no external audit has reviewed it. Access from outside the local network is outside the trust model and requires an authentication that Bobine 7.1.0 does not provide.
