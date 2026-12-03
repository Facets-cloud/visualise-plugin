# Visualise

A Claude Code and Codex plugin for showing rich interactive A2UI surfaces and responding to user actions. The plugin includes a skill and a launcher; it downloads the matching verified daemon binary on first use. It supports macOS and Linux on amd64 and arm64.

Install through the plugin marketplace, then ask the agent to visualise a document, audit, status, or choice. The agent provides a local browser URL. Surfaces remain on your machine. Use `A2UI_BIN` to select a development binary, or `A2UI_HOME` to choose the state and cache directory. See the skill's loop reference for Codex sandbox requirements.

To refresh the generated catalog, run `scripts/update-catalog.sh <catalog.json path or release version>` with the catalog.json produced by the source build.
