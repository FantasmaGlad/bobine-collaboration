# Performance

Last update: 2026-12-06. Stable 6.0.0 (6e717860) against the Canary of 7.0.0, built from Bobine main at 42f38413.

Every chart shows the same measure on both versions, on one scale. A white bar is the Stable, a black bar is the Canary; lower is better for every measure on this page. Where a version was not measured, the chart says so instead of showing a bar.

## How the numbers are taken

The desktop measures come from one Linux desktop with 16 hardware threads. Each version runs as its own server on a free port with its own data: a seeded library of 3 000 tracks, 800 videos and 60 schedule entries. One pass requests every route several times and keeps the median. Three passes are taken per version, alternating between the two versions, and the charts show the median of the three passes.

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

Searches and catalog pages are faster. The health check, outputs, videos, playlists, schedule and settings are within the noise. Peak memory is 3.3 MB (2%) higher on the Canary: the full-text search index of 7.0.0 costs memory that 6.0.0 did not spend.

## Measured once per version

![Android application start, time to bind](performance/android-app-start.svg)

![Reading the metadata of one MP4 video](performance/video-metadata.svg)

![Schedule, two months of entries](performance/schedule-two-months.svg)

![Going back to the radio library](performance/back-to-radio-library.svg)

![Going back to the schedule](performance/back-to-schedule.svg)

The list of radio albums, with 3 000 albums on the Linux desktop, went from between 33 and 41 ms to between 17 and 23 ms.

## Measured on the Canary only

These have no Stable point yet, so they are not a comparison. The television numbers were taken on 2026-12-05 and predate the latest response changes.

![Catalog, first page of 100, on a television](performance/tv-catalog.svg)

![Outputs list on a television](performance/tv-outputs.svg)

On the same television with the radio playing, the application used 32% of one processor core and the web view 21%.

## Not measured

| Item | State |
| :--- | :--- |
| graphics processor load | not measured on any device |
| Stable 6.0.0 on a television | not measured: the television runs the Canary |
| Windows and macOS | not measured |
| the Canary on a television after the latest changes | not measured yet |
