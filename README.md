# Visualise

A Claude Code and Codex plugin for interactive visual conversation on a live A2UI page. The agent keeps the shared screen updated as the user's clicks and messages return to it. Use it for choices, input, plans, progress, comparisons and results.

Install through the plugin marketplace and ask the agent to show an interactive visual. The agent provides a local browser URL. Surfaces remain on your machine. The plugin includes a skill and launcher that downloads the matching verified daemon binary on first use. It supports macOS and Linux on amd64 and arm64. Use `A2UI_BIN` to select a development binary, or `A2UI_HOME` to choose the state and cache directory. See the skill's loop reference for Codex sandbox requirements.

To refresh the generated catalog, run `scripts/update-catalog.sh <catalog.json path or release version>` with the catalog.json produced by the source build.
