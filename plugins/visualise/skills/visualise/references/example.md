# Worked conversation: choose a plan

Validate and push [example-page.json](example-page.json) immediately. It defines the heading and section containers; `comparison` and `actions` are pending, so their frames appear. Give the returned URL to the user and start one background waiter using the returned surface ID.

```text
Skeleton -> comparison update -> actions update -> user chooses -> selection update
```

As each section is ready, run `a2ui update <id> example-comparison.json --json`, then `a2ui update <id> example-actions.json --json`. The actions emit `choose_plan` with `context.plan` set to `A` or `B`. The daemon supplies the message bar.

When the waiter returns the Plan A action, save its `last` sequence, then send [example-update.json](example-update.json) with `a2ui update <id> example-update.json --json`. The daemon maps the example surface ID to the actual surface. Say "Plan A selected." in chat and wait again with `--after <last>`. Adapt the update for Plan B or a typed reply. This selection does not authorize an outward action; confirm in chat before one.
