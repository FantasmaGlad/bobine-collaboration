# Quick start

This guide takes Bobine 7.1.0, the latest Stable release, from installation to a video playing on a screen. It needs one computer or Android TV on a local network, and a video file.

## Install

Download the package for your system from the download table of the [Bobine README](https://github.com/FantasmaGlad/Bobine#download), which lists the supported systems, or install it from a terminal as described under [Install from a terminal](https://github.com/FantasmaGlad/Bobine#install-from-a-terminal). To check a download before installing it, follow [Verification](https://github.com/FantasmaGlad/Bobine/blob/main/docs/SECURITY.md#verification).

## Start

On Linux, Windows or macOS, start Bobine from the applications menu. It starts its server, shows an icon in the system tray and opens the administration in the default web browser.

On Android TV, open Bobine. The television shows the screen of the Wired output. Open the administration from a phone or a computer, as below.

## Open the administration from another device

On a device of the same local network, open this address in a web browser:

```text
http://bobine.local:1903
```

When port 1903 is taken, Bobine uses the first free port from 1904 to 1913, then a free port assigned by the system. Where the name bobine.local does not resolve, use the IP address of the machine with the same port. By default, Bobine answers devices of the private networks only; see the [threat model](reference/threat-model.md).

## Add a video

Open Library, drag a video onto the drop area or click it to choose a file, then start the upload. MP4 and MKV are the recommended formats. The video appears in the library once its import ends.

## Play it

The administration opens on the page of the Wired output, the screen connected to the machine. If its Screen output setting is not Kiosk, choose Kiosk. Select the video in the list below and press Play: the video plays on the Wired screen. Open the screen shows that screen in a new browser tab.

To play on another screen of the network, open the Network 1 output on that device as described in [Outputs and screens](overview.md#outputs-and-screens), then play the video from the Network 1 Output page.

## Same steps from a terminal

The bobine command does what the interface does. List the videos with their identifiers, then play one on the Wired output:

```bash
bobine media list --kind video
bobine play video <id> --channel cable
```

Add --host followed by an address to drive another machine. Every command and route is listed on [bobine.fit](https://bobine.fit/en/commands).
