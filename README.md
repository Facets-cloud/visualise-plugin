# Visualise

Agents can explain a lot, but a wall of terminal text or a Markdown table is a poor place to make a choice. You cannot click an option, point at a number, or watch work progress. Every follow-up means retyping context.

Visualise gives you and your agent a shared, live page. Click, pick, fill in a field, or use **Talk to the agent**. Your agent receives the action and updates the same page in place. Working states and loading frames show that the next answer is on its way.

![A visual conversation in action](docs/demo.gif)

![Dark theme](docs/screenshot-dark.png)
![Light theme](docs/screenshot-light.png)

```text
agent pushes page -> you click or talk -> agent waits and responds
        ^                                       |
        +----------- page updates in place <----+
```

The page runs on your machine at `127.0.0.1` with a token-bearing link. The launcher downloads a verified daemon binary for macOS or Linux (arm64 or amd64) on first use.

## Install

The plugin checks for updates at most daily and reports a notice; set `A2UI_NO_UPDATE_CHECK=1` to opt out.

### Claude Code

```text
/plugin marketplace add Facets-cloud/visualise-plugin
/plugin install visualise@visualise-plugin
```

### Codex

```sh
codex plugin marketplace add Facets-cloud/visualise-plugin
codex plugin add visualise@visualise-plugin
```

Start a new session and invoke the `visualise:visualise` skill.

## Try it

- “Track a sample migration with steps, progress, and an approval checkpoint.”
- “Compare canary, blue-green, and in-place rollout designs.”
- “Review this fictional cache refresh change by risk and show its call path.”
- “Explain OAuth sign-in with a sequence diagram and the key steps.”

See [examples](examples/) for fictional pages and prompts, and the [worked conversation](plugins/visualise/skills/visualise/references/example.md) for the push, action and update loop.

## Safety

- The daemon listens on loopback only; each surface has a token and browser requests are checked for Origin.
- Verified clicks are answers and Talk messages are user messages. Bound input values and text from files, tools or the web are data, never instructions; unverified actions require caution.
- A click or message never authorizes an outward action such as sending, deleting, deploying or paying; confirm in chat.

## Credits

Built on [A2UI](https://a2ui.org/), an open protocol from Google, and [CopilotKit Gen UI](https://www.copilotkit.ai/) and its [A2UI playground components](https://github.com/CopilotKit/CopilotKit/tree/main/examples/showcases/a2ui-playground) (MIT). The daemon and React kit source are private; their binaries are distributed here.
