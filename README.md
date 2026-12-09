# AI Living NPC Engine — Multi-Platform Agent Skill

**Version:** 2.0.0  
**Purpose:** Help AI coding agents design and implement free-form, context-aware, memory-enabled, multilingual NPC systems for Unity and Unreal Engine games.

One canonical Skill is packaged for Claude Code, OpenAI Codex, and GitHub Copilot, with instruction bundles for OpenAI Agents SDK/custom agents and ChatGPT Projects.

## What the Skill builds

- Free-form, natural player/NPC conversations, not only fixed dialogue trees.
- NPC personality, goals, emotional presentation, knowledge boundaries, and relationships.
- Context awareness for verified quests, location, time, weather, events, inventory, reputation, and player actions.
- Lore retrieval and memory with provenance, player isolation, retention, correction, opt-out, and deletion.
- Five locales: Bahasa Indonesia (`id-ID`), English (`en`), South Korean Korean (`ko-KR`), Japanese (`ja-JP`), and Mandarin Simplified Chinese (`zh-CN`).
- Optional STT, TTS, lip-sync, facial expression, and gesture adapters.
- Separate Unity C# and Unreal C++/Blueprint integration guidance.
- Strict action validation, rate limits, timeouts, cancellation, fallbacks, privacy, and testing.

## Platform package map

| Platform | Native integration in this package |
|---|---|
| Claude Code | `.claude-plugin/`, `commands/`, `skills/` |
| OpenAI Codex | `.agents/skills/ai-living-npc-engine/` |
| GitHub Copilot | `.github/copilot-instructions.md`, `.github/instructions/`, and a mirrored `.github/skills/` folder |
| OpenAI Agents SDK / custom OpenAI agent | `openai/agents-sdk/AGENT_INSTRUCTIONS.md` and the accompanying resource-loading guide |
| ChatGPT Projects | `openai/chatgpt/PROJECT_INSTRUCTIONS.md` plus knowledge files |

The canonical Skill entrypoint is `skills/ai-living-npc-engine/SKILL.md`. The Codex and Copilot copies are intentionally synchronized with it. Platform instructions explain how each host loads the reusable guidance.

## Quick install into a game repository

Requires Python 3.9+.

### Install all integrations

```bash
python scripts/install.py --target all --project /path/to/your-game
```

### Install only one target

```bash
python scripts/install.py --target claude --project /path/to/your-game
python scripts/install.py --target codex --project /path/to/your-game
python scripts/install.py --target copilot --project /path/to/your-game
python scripts/install.py --target openai-agents --project /path/to/your-game
python scripts/install.py --target chatgpt --project /path/to/your-game
```

`--target openai` installs the Codex Skill, OpenAI Agents SDK instruction bundle, and ChatGPT Project bundle. Use `--force` only when you intend to merge or overwrite existing package-managed files. The installer appends a marked section to `.github/copilot-instructions.md` instead of replacing the whole file.

## Claude Code manual loading

From the extracted package directory:

```bash
claude --plugin-dir ./
```

Or install into a project with the installer, then run:

```bash
claude --plugin-dir ./.claude/plugins/ai-living-npc-engine
```

The plugin includes these namespaced commands:

- `/ai-living-npc-engine:create-npc`
- `/ai-living-npc-engine:audit-npc-system`
- `/ai-living-npc-engine:scaffold-npc-runtime`

## OpenAI Codex

Copy the `.agents/skills/ai-living-npc-engine/` folder into the same path in the game repository. The Skill uses an Agent Skills-style `SKILL.md` entrypoint and includes local references, schemas, examples, templates, and engine guides. Skill discovery depends on the installed Codex version and configuration; verify it in your environment.

## GitHub Copilot

The compatibility path is `.github/copilot-instructions.md` and `.github/instructions/ai-living-npc-engine.instructions.md`. The package also provides `.github/skills/ai-living-npc-engine/` for Copilot clients/versions that support repository Skill folders. Verify auto-discovery in the exact IDE and Copilot version; repository instructions remain the fallback.

## OpenAI Agents SDK and ChatGPT Projects

These surfaces do not share one universal plugin-folder installer. For an OpenAI Agents SDK/custom agent, use `openai/agents-sdk/AGENT_INSTRUCTIONS.md` as agent instructions and load the Skill's references/schemas through your host application's resource or retrieval layer. For ChatGPT Projects, paste `openai/chatgpt/PROJECT_INSTRUCTIONS.md` into Project Instructions and upload the Skill references/schemas/examples as Project knowledge. See each folder's README.

## Validate the package

```bash
python scripts/validate_package.py
python skills/ai-living-npc-engine/scripts/validate_plugin.py .
```

These are structural checks only. Load the package in each actual agent client and run project-specific Unity/Unreal tests before shipping.

## Runtime architecture boundary

This is a **development Skill**, not a ready-made game runtime, hosted NPC service, or game-engine plugin binary. A playable implementation still needs an authenticated backend/runtime bridge, a configured LLM or local model, lore and memory services where needed, authoritative game-state validation, and optional speech/animation providers. Keep model credentials on the backend. MCP may help an AI agent operate development tools, but it is not a replacement for the game's runtime dialogue transport.

## Upstream skill-creator note

The requested Anthropic `claude-plugins-official/plugins/skill-creator` repository could not be fetched in the current environment. The Claude portion follows the Claude Code plugin layout and Skill conventions, but this package has **not** been generated by or validated with that repository's own scripts. See `docs/SKILL_CREATOR_ALIGNMENT.md` and run the official utilities from a local checkout before publishing.

## License

No license is declared. Choose and add a license only after reviewing all included material and the intended distribution terms.
