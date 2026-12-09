# Threat model

| Subject | Rule |
| :--- | :--- |
| protected | screen control, library and media, configuration, logs; the host: no write outside the data folders, no process on arbitrary input, no unverified update |
| trust | the local network, without accounts or passwords; api/network_guard.py refuses clients outside private networks (plus BOBINE_ALLOWED_NETWORKS), even behind a proxy; api/origin_guard.py refuses any untrusted host (403, close 1008 on WebSocket), so DNS rebinding neither reads nor writes the API; writes and WebSockets from the same origin only; exposure on an open Wi-Fi is accepted |
| outside the model | any access from outside the local network (relay, open port): it requires an authentication |
| served interface | api/security_headers.py: CSP with 'unsafe-inline' while the static Next export produces inline code, connect-src to the joined server, frame-ancestors 'self', nosniff, Referrer-Policy same-origin |
| untrusted input | chunked uploads and archives bounded; images opened by Pillow limited to accepted formats on desktop, by ImageDecoder on Android, ffmpeg reading only still-image demuxers recognized by content; audio and MP4 metadata read by the Rust media component over a bounded protocol, fuzzed in CI; storage paths resolved under their root; imported configuration checked all or nothing; an update downloaded by Bobine installed only if its SHA-256 equals the digest GitHub reports for the release file, and refused when no digest is reported; install.ps1 checks its installer against the signed SHA256SUMS |
| native boundaries | the WebView exposes BobineNative to the page script: a script injection would reach the bridge, the CSP limits sources; each Rust component runs in its own child process with a bounded JSON protocol; no shell=True |
| publication | actions pinned by commit, the Android keystore limited to a dedicated environment, SHA256SUMS signed with GPG, signed repositories, dependency audit and provenance attestation in CI |
