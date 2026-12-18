# Website

bobine.fit is a static site, Vite, React and TypeScript rendered to dist/ at build time, served by GitHub Pages behind a CDN. No server dependency, no cookie, no localStorage, no analytics. It holds home, commands, API, legal and privacy pages in French and English, and install.ps1.

| Domain | Folder | Role |
| :--- | :--- | :--- |
| assembly | src/app/ | App, entry point, prerender |
| visual base | src/styles/ | tokens (light and dark slate, contrast of at least 7:1), reset |
| routing | src/routing/ | routes, metadata, links, not found page |
| frame | src/chrome/ | header and footer with the GitHub and GitLab marks |
| home | src/features/home/ | release data, download counts, platform table, terminal install |
| reference | src/features/reference/ | command and API reference read from Bobine at the latest Stable tag |
| legal | src/features/legal/ | legal notice and privacy |
| static build | scripts/build/ | release lookup, prerender, sitemap, robots, manifest |

CI checks, gathered by the required check ci-ok: a policy script (root entries, secrets, emoji, pushed commits), ShellCheck, tsc, biome, node tests, contrast pairs, asset registry, the build and its downloads.json, the production dependency audit, dependency review, actionlint, zizmor and CodeQL. After deployment, a smoke test checks the served site, install.ps1 included, and requires its security headers, an enforced Content-Security-Policy among them. The site rebuilds every day to pick up the download count.

## packages.bobine.fit portal

Pages generated from bobine-packages main by scripts/build-portal.mjs and checked by scripts/check-portal.mjs: black on white, one column, one script to copy commands.
