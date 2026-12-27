---
name: clonetax
description: Plants harmless decoy routes, API docs, feature flags and architecture notes so AI copybots and scrapers waste budget cloning the wrong thing, with a canary to recognise copied decoys. Use when the user wants anti-clone, anti-scraping, decoy, honeypot or copy-protection help for a website or app.
license: MIT
metadata:
  author: Awais Khan
  version: 1.0.0
---

# CloneTax

Someone can point an AI agent at your site and clone the visible product in
an afternoon. CloneTax does not stop that. It taxes it: plausible decoy
surfaces that a copying agent burns tokens, time and money rebuilding, while
your real users never see them.

Honest limits first: this raises cloning cost, it is not DRM, not a legal
shield, and a careful human will spot decoys. Never promise prevention.

## Rules that keep it harmless

1. **Never deceive real users.** Decoys are unlinked from real UI, marked
   noindex, and disallowed in robots.txt. No fake testimonials, no fake
   pricing shown to visitors, no fake reviews.
2. **No secrets, ever.** No keys, tokens, real endpoints with auth, real
   user data, or internal hostnames in a decoy. Dummy data only.
3. **Canary everything.** Every decoy carries one unique canary string. If
   a clone ships your canary, you have evidence it copied the decoy.
4. **Owner-readable.** The decoy folder says plainly it is decoys and how
   to delete it. Future you must never mistake decoy for real architecture.
5. **Build must stay green.** Decoys are static files or unlinked routes.
   Run the build and tests after planting; revert if anything breaks.

## Run it

1. Audit the app first: framework, public routes, sitemap, robots.txt.
   List what a cloner would copy first.
2. Generate decoys with the bundled CLI:
   `python3 bin/clonetax.py init --name <app> --out decoys --count 12`
   Or hand-write the same shapes: routes.json, api-decoys.json,
   feature-flags.json, ARCHITECTURE-DECOY.md, canary.txt.
3. Make decoys plausible for this product category: feature names a rival
   would expect, versioned API paths, flags defaulting off. Plausible, not
   copied from any real competitor.
4. Wire safely: unlinked routes or static files only, noindex meta,
   robots.txt Disallow lines from robots-snippet.txt, excluded from sitemap.
5. Verify: `python3 bin/clonetax.py audit decoys`, then build/test, then
   click through the real site as a user and confirm nothing changed.
6. Report: decoy count, canary string, where they live, how to remove,
   and the honest limit in one line.

Detail: [references/playbook.md](references/playbook.md)
