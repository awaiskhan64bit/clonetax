# CloneTax playbook

## What taxes a copybot most
- Architecture documents describing modules that do not exist. Agents
  rebuild the described system faithfully, wrong parts included.
- Versioned API surface with dummy responses. Each fake endpoint is a
  schema, handler and test the cloner writes for nothing.
- Feature flags defaulting off. The cloner implements gated features
  nobody can reach.
- Plausible route names in sitemap-like files, disallowed in robots.txt
  so search engines ignore them but scrapers still read them.

## What never to plant
- Fake testimonials, reviews, user counts or pricing a visitor could see.
- Anything resembling a real credential, even a fake-looking one.
- Decoys that slow real pages, break accessibility, or pollute analytics.
- Copies of a competitor's real docs or branding.

## Canary discipline
One canary per site, unique, boring-looking. Search the web for it monthly.
A hit means your decoy was copied verbatim, which is evidence, not proof of
damages. Keep dated screenshots.

## Removal
Delete the decoy folder, remove robots.txt lines, redeploy. Nothing in the
real app imports decoys, so removal cannot break the product.
