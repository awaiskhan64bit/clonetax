# CloneTax

**Tax the copybots.** Plant harmless decoys so AI agents cloning your site
waste budget rebuilding the wrong thing.

Free and open source, MIT. By Awais Khan (awaisdev64bit).

## Paste this into your AI agent

> Add the CloneTax skill from this repo and plant decoys in my app.
> Follow its rules: unlinked, noindex, no secrets, canary everything,
> and prove my build still passes.

Works with Claude Code, Codex, Cursor and any agent that reads SKILL.md.

## Or run the CLI yourself

```bash
python3 bin/clonetax.py init --name my-app --out decoys --count 12
python3 bin/clonetax.py audit decoys
```

That writes decoy routes, API endpoints, feature flags, a decoy
architecture doc, a robots.txt snippet and a unique canary string.

## Honest limits

CloneTax raises the cost of cloning. It does not prevent cloning, it is
not DRM, and a careful human will spot decoys. Decoys must never deceive
real users: unlinked, noindex, dummy data only, no fake testimonials or
pricing. See SKILL.md for the full rules.

## Layout

- `SKILL.md` the agent skill
- `bin/clonetax.py` zero-dependency generator and auditor
- `references/playbook.md` what taxes copybots, what never to plant
- `examples/` sample generated decoys
- `tests/` CLI tests

MIT license. Use it, fork it, ship it.
