# Contributing

Anyone may read this repository. A change starts with an issue and lands through a pull request to main. Every change follows [COLLABORATION.md](COLLABORATION.md).

One subject per pull request, on a branch named docs/short-topic.

Commit messages read docs(scope): what changed. The scope is the file or folder: status, roadmap, reference, site.

Write plain English in short sentences and short sections, with no bold in running text and no decoration.

One fact lives in one file; the others link to it.

A new page gets its line in SUMMARY.md at the root, or the site build fails. Link to a folder, not to its README.md.

A decision is recorded in its issue: the rule and what was set aside.

Never add a secret, password, token, local path or personal data. See [SECURITY.md](SECURITY.md).

The site [docs.bobine.fit](https://docs.bobine.fit) is built by mdBook from main after each merge. Its release pages are generated from docs/releases of Bobine. To preview it, with [mdBook](https://github.com/rust-lang/mdBook) installed:

```bash
git clone --filter=blob:none https://github.com/FantasmaGlad/Bobine /tmp/bobine
BOBINE_RELEASES=/tmp/bobine/docs/releases site/build.sh /tmp/bobine-docs
```

Code changes go to the repository that holds the code. Its own CONTRIBUTING file says how, for example [Bobine](https://github.com/FantasmaGlad/Bobine/blob/main/docs/CONTRIBUTING.md).
