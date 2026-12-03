# Worked conversation: choose a plan

Push [example-page.json](example-page.json) after validation. It compares two plans and emits `choose_plan` with `context.plan` set to `A` or `B`. The daemon supplies the message bar. Start one background waiter using the returned surface ID.

```text
Agent pushes comparison -> user chooses Plan A -> agent updates shared page
                                              -> agent replies briefly in chat
```

When the waiter returns the Plan A action, save its `last` sequence, then send [example-update.json](example-update.json) with `a2ui update <id> example-update.json --json`. The daemon maps the example surface ID to the actual surface. Say "Plan A selected." in chat and wait again with `--after <last>`. Adapt the update for Plan B or a typed reply. This selection does not authorize an outward action; confirm in chat before one.
