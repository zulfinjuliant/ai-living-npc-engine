# Platform Compatibility and Installation Modes

| Platform | Included integration | Loading model | Notes |
|---|---|---|---|
| Claude Code | `.claude-plugin/`, `commands/`, `skills/` | Claude Code plugin directory or marketplace | Native Claude Code plugin structure. |
| OpenAI Codex | `.agents/skills/ai-living-npc-engine/` | Agent Skills discovery | Requires Agent Skills support in the installed Codex version. |
| OpenAI Agents SDK / custom API agent | `openai/agents-sdk/AGENT_INSTRUCTIONS.md` | Agent instructions + app-provided resources/tools | No universal plugin installer; host app must load the Skill references. |
| ChatGPT Projects | `openai/chatgpt/PROJECT_INSTRUCTIONS.md` | Project instructions + uploaded knowledge | Not an installable runtime plugin. |
| GitHub Copilot | `.github/copilot-instructions.md`, `.github/instructions/`, optional `.github/skills/` | Repository instructions; optional Skill folder depending on client/version | The root instructions file is the broad compatibility path. Skill-folder auto-discovery can vary. |

## Important distinction

A development Skill tells an AI coding agent how to design or build NPC systems. It is not the game runtime itself. A playable NPC still requires the game engine adapter, an authenticated backend, an LLM provider or local model, lore/memory services where needed, and server-side action validation.

## Language support

The Skill targets `id-ID`, `en`, `ko-KR`, `ja-JP`, and `zh-CN`. Actual text quality and STT/TTS voice availability depend on the model and speech providers configured by the game project. Test with native-language reviewers before release.
