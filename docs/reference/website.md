# Website

bobine.fit is a static site, Vite, React and TypeScript rendered to dist/ at build time, served by GitHub Pages behind a CDN. No server dependency, no cookie, no localStorage, no analytics. It stays minimal by decision: home, commands, API, legal and security pages in French and English, and install.ps1.

| Domain | Folder | Role |
| :--- | :--- | :--- |
| assembly | src/app/ | App, entry point, prerender |
| visual base | src/styles/ | tokens (light and dark slate, contrast of at least 7:1), reset |
| routing | src/routing/ | routes, metadata, links, not found page |
| frame | src/chrome/ | header and footer with the GitHub and GitLab marks |
| home | src/features/home/ | release data, download counts, platform table, terminal install |
| reference | src/features/reference/ | command and API reference from JSON copied from Bobine |
| legal | src/features/legal/ | legal notice and privacy |
| static build | scripts/build/ | release lookup, prerender, sitemap, robots, manifest |

CI checks: a policy script (inputs, secrets, emoji, pushed commits), ShellCheck, tsc, biome, node tests, contrast pairs, asset registry, parity of the reference with Bobine, the build and its downloads.json. After deployment, a smoke test checks the served site, install.ps1 included. The site rebuilds every day to pick up the download count.

## packages.bobine.fit portal

Pages generated from bobine-packages main by scripts/build-portal.mjs and checked by scripts/check-portal.mjs: black on white, one column, one script to copy commands.
