# Performance

Last update: 2026-12-08. Stable 6.0.0 (6e717860) against Stable 7.0.0, measured on Bobine main at a9e7e298, six commits before the release tag, none of which touches how requests are served.

Every chart shows the same measure on both versions, on one scale. A white bar is 6.0.0, a black bar is 7.0.0; lower is better for every measure on this page. Where a version was not measured, the chart says so instead of showing a bar.

## How the numbers are taken

The desktop measures come from one Linux laptop with 16 hardware threads. Each version runs as its own server on a free port with its own data: a seeded library of 3 000 tracks, 800 videos and 60 schedule entries. One pass requests every route several times and keeps the median. Three passes are taken per version in one session, the versions alternating, and the charts show the median of the three passes.

The machine was in normal use during the passes. A single pass on this machine can move by half from one run to the next, which is why the passes alternate; treat a difference under 15% as no difference.

The device measures were taken once per version on real hardware and are labelled as such.

## Server responses, Linux desktop

![Server start](performance/server-start.svg)

![Catalog, first page of 100](performance/catalog-first-page.svg)

![Catalog, page 30](performance/catalog-page-30.svg)

![Search for one word](performance/word-search.svg)

![Search for a phrase](performance/phrase-search.svg)

![Search in the radio library](performance/radio-search.svg)

![Health check](performance/health.svg)

![Health check during five continuous searches](performance/health-under-load.svg)

![Outputs list](performance/outputs.svg)

![Videos, first 100](performance/videos.svg)

![Playlists](performance/playlists.svg)

![Schedule](performance/schedule.svg)

![Settings](performance/settings.svg)

![Peak memory of the server](performance/peak-memory.svg)

Searches, catalog pages and the outputs list are faster. Server start, the health check, videos, playlists, schedule and settings are within the noise. Peak memory is 4.7 MB (3%) higher on 7.0.0: its full-text search index costs memory that 6.0.0 did not spend.

## Measured once per version

![Android application start, time to bind](performance/android-app-start.svg)

![Reading the metadata of one MP4 video](performance/video-metadata.svg)

![Schedule, two months of entries](performance/schedule-two-months.svg)

![Going back to the radio library](performance/back-to-radio-library.svg)

![Going back to the schedule](performance/back-to-schedule.svg)

The list of radio albums, with 3 000 albums on the Linux desktop, went from between 33 and 41 ms to between 17 and 23 ms.

## Measured on 7.0.0 only

These have no 6.0.0 point, so they are not a comparison. The television numbers were taken on 2026-12-08 on the last Canary before the release, over Wi-Fi.

![Catalog, first page of 100, on a television](performance/tv-catalog.svg)

![Outputs list on a television](performance/tv-outputs.svg)

On the same television, 32 simultaneous clients were served without an error. On 2026-12-05, with the radio playing, the application used 32% of one processor core and the web view 21%.

## Not measured

| Item | State |
| :--- | :--- |
| graphics processor load | not measured on any device |
| Stable 6.0.0 on a television | not measured: the television ran the Canary |
| Windows and macOS | not measured |
