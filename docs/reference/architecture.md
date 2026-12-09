# Architecture

The rules are in [COLLABORATION.md](../../COLLABORATION.md), under Code hygiene and Architecture.

## Backend packages

| Package | Holds |
| :--- | :--- |
| api/ | routes by domain under api/routes/, the contract (contract.py), guards, errors, static files; no business logic |
| cli/ | the bobine command, a pure HTTP client on the standard library, commands declared in cli/specs/ |
| outputs/ | the canonical table of outputs (registry.py), modes and shared metadata |
| playback/, radio/, signage/ | video and audio playback engines, radio per output, the visuals loop |
| scheduling/ | occurrences, launches, scheduled tasks, recovery after a restart |
| updates/ | GitHub lookups, versions, artifacts, Android guard, scheduled updates |
| catalog/, metrics/, media_assets/, videos/ | paged SQL catalog, metrics, the shared core of backgrounds and visuals, the video library |
| inputs/, network/, host/, paths/, process/ | input table, network and mDNS, host detection, data paths, subprocesses |
| hardware/, devices/, storage/, desktop/ | system domains, drivers per platform behind a registry |
| events/, imports/, media/, settings/ | activity log and WebSocket manager, import jobs and archives, probes, images and renditions, stored settings |
| notifications/ | catalog of the events that notify, feed read by the tray and by the Android service, disk space and output watches |
| config_apply/, reference/ | JSON appliers per domain, export of the command and API reference |
| models/, database/ | SQLAlchemy models by domain, engine, sessions, idempotent migrations, foreign keys |
| utils/ | helpers without a domain of their own; never a new catch-all |

## Splitting code

Python: a module that grows becomes a package of the same name; a service class splits into mixins (playback/, radio/, storage/service/); routes form a package: one router without prefix per module, included by __init__.py with the original prefix and tag, or one shared router in core.py that each module registers on (playback, settings); fixed paths before parameter paths. A test that patches an attribute patches it in the module that reads the name.

TypeScript: components by domain under components/domain/, hooks useX.ts beside them, pure computations in lib/ tested by node --test. React hooks without lint exceptions. Imperative logic with closures (player, socket, follower) lives in module functions on an explicit state, not in a factory of closures. Top-level branches of a component are render functions, not components, when the branches render the same element, otherwise React unmounts it and the page jumps. The CSS cascade follows the import order of styles/index.css, without @layer or per-page CSS.
