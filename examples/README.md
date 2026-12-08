# Interactive examples

Each page starts with an overview, offers a named drill-down, and has a matching `-update.json` showing the page after that click. Push a starting page with the visualise launcher, then send its update file with `a2ui update <surface-id> examples/<name>-update.json --json`. These examples use fictional data; an update only changes the sample page.

- [Agent task tracker](agent-task-tracker.json): follow a migration with progress and a review gate. Click **Explain the data review** to inspect sample validation. [Clicked state](agent-task-tracker-update.json). [![Preview](../docs/images/example-agent-task-tracker.png)](../docs/images/example-agent-task-tracker.png)
- [Pick an approach](pick-approach.json): compare three rollout designs. Click **Dive deeper into canary** for its steps and checkpoints. [Clicked state](pick-approach-update.json). [![Preview](../docs/images/example-pick-approach.png)](../docs/images/example-pick-approach.png)
- [PR review](pr-review.json): group changed files by risk. Click **Explain refresh.ts** to inspect the retry path. [Clicked state](pr-review-update.json). [![Preview](../docs/images/example-pr-review.png)](../docs/images/example-pr-review.png)
- [OAuth explainer](oauth-explainer.json): see the authorization flow. Click **Dive deeper into the code exchange** for validation details. [Clicked state](oauth-explainer-update.json). [![Preview](../docs/images/example-oauth-explainer.png)](../docs/images/example-oauth-explainer.png)
- [Service dashboard](service-dashboard.json) shows checkout KPIs, service health and incident activity. Click **Explain payment retries** to see the evidence behind the rollout hold. [Clicked state](service-dashboard-update.json).

The tracker also includes a [later progress update](agent-task-tracker-progress-update.json) for the whole migration run. It moves the timeline forward and records the sample review; it does not authorize real data movement or traffic changes.
