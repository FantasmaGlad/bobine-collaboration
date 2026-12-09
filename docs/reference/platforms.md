# Platforms

Every system change covers the four profiles; only real hardware validates a profile.

| Profile | Package | Constraints |
| :--- | :--- | :--- |
| Android and TV | APK through Chaquopy | seccomp-bpf, media on slow FUSE external storage, database on internal storage; Python 3.11 in the TV variant |
| Linux desktop | deb, rpm, pacman | non-root session, X11 or Wayland, XDG tray, systemctl --user |
| Windows | Inno Setup | no console (CREATE_NO_WINDOW), self-repairing installer |
| macOS | .dmg, one for Apple Silicon and one for Intel | LaunchAgent, caffeinate |

Every system detection has a fallback (None or a default), never a 500. Android is detected only by app.host.android_runtime.is_android(): the 3.11 runtime of the TV does not answer Android. Since 7.0.0 the Android profile runs Pydantic 2 with its compiled core, like the desktop; the backend-android-compat job runs the whole suite with the versions pinned for Android.

Vocabulary: an output (Wired, Network 1, Network 2; the radio is a mode of an output) is not an update channel (Stable, Beta, Canary).

## Benches

Browser benches live in scripts/browser-bench/: e2e_firefox.py --resume against a test backend started by run_test_backend.py on the port given as argument (8078 by default); throttle_proxy.py simulates a room Wi-Fi (3 MB/s, 10 ms); monitor.js measures loop delay and frame gaps. Limits: no GPU, Linux only, synthetic media.
