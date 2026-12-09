# Installation Guide

## 1. Extract the ZIP

Extract `ai-living-npc-engine-multi-platform-v2.0.0.zip` to a local directory.

## 2. Run the installer

```bash
python scripts/install.py --target all --project "/absolute/path/to/your/game"
```

Available targets: `claude`, `codex`, `copilot`, `openai-agents`, `chatgpt`, `openai`, and `all`.

Use `--force` only when package-managed files may be overwritten/merged. Existing Copilot instructions are preserved and the Skill's guidance is added between markers.

## 3. Finish platform setup

### Claude Code

```bash
claude --plugin-dir ./.claude/plugins/ai-living-npc-engine
```

Check that the Skill and commands appear in the Claude Code session.

### OpenAI Codex

Confirm the Skill is present at `.agents/skills/ai-living-npc-engine/SKILL.md`. Use the current Codex client/configuration's Agent Skills discovery mechanism and test a request that explicitly invokes the Skill.

### GitHub Copilot

Open the repository in a supported Copilot IDE. Verify that `.github/copilot-instructions.md` is applied. If the installed Copilot client supports repository Skill folders, it may also discover `.github/skills/ai-living-npc-engine/SKILL.md`; otherwise, the repository instruction file points to the detailed Skill folder.

### OpenAI Agents SDK / custom agent

Load `docs/ai-living-npc-engine/openai-agents-sdk/AGENT_INSTRUCTIONS.md` into the agent's instruction configuration. Provide the included references and schemas through your application's resource/context-loading implementation. The SDK host must decide how to load files; there is no universal skill-folder autoloader guaranteed by this bundle.

### ChatGPT Projects

Paste `docs/ai-living-npc-engine/chatgpt-project/PROJECT_INSTRUCTIONS.md` into Project Instructions. Upload the `knowledge/` resources from the same folder, or the corresponding references/schemas/examples from this package.

## 4. Validate

Run in the extracted package:

```bash
python scripts/validate_package.py
python skills/ai-living-npc-engine/scripts/validate_plugin.py .
```

Then verify loading inside the target clients. The included validators do not test live agent discovery or compile game code.

## 5. Connect the game runtime

The Skill does not make the NPC conversational inside a shipped game on its own. Implement an authenticated runtime bridge and backend, configure the LLM/STT/TTS providers, feed verified world state and lore, and enforce action permissions in authoritative game code. Keep provider secrets off clients.
