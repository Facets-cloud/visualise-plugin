# Examples

These pages use fictional data. Validate and push a page with the visualise launcher; the daemon adds the **Talk to the agent** bar. See the [worked conversation](../plugins/visualise/skills/visualise/references/example.md) for the full interaction loop.

- [Agent task tracker](agent-task-tracker.json): a migration timeline with progress and a review gate. Prompt: “Track a sample migration with steps, progress, and an approval checkpoint.” [![Preview](../docs/images/example-agent-task-tracker.png)](../docs/images/example-agent-task-tracker.png)
- [Pick an approach](pick-approach.json): compare three rollout designs and inspect a traffic-flow diagram. Prompt: “Compare canary, blue-green, and in-place rollout designs.” [![Preview](../docs/images/example-pick-approach.png)](../docs/images/example-pick-approach.png)
- [PR review](pr-review.json): review files by risk, inspect a call graph, and ask for a file explanation. Prompt: “Review this fictional cache refresh change by risk and show its call path.” [![Preview](../docs/images/example-pr-review.png)](../docs/images/example-pr-review.png)
- [OAuth explainer](oauth-explainer.json): sequence diagram, ordered steps, and a compact comparison. Prompt: “Explain OAuth sign-in with a sequence diagram and the key steps.” [![Preview](../docs/images/example-oauth-explainer.png)](../docs/images/example-oauth-explainer.png)

## Showing a task update

After the tracker is on screen, send the operations in [agent-task-tracker-update.json](agent-task-tracker-update.json) with `a2ui update <surface-id> agent-task-tracker-update.json --json`. The progress bar and timeline move forward in place, and the approval gate becomes a recorded status. The tracker does not authorize real data movement or traffic changes.
