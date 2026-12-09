---
description: Design a context-aware conversational NPC for the current game project
argument-hint: "[NPC name or role] [optional: engine or game context]"
---

Use the `ai-living-npc-engine` Skill to design and, where appropriate, implement a new conversational NPC for this project.

First inspect the project files and identify the game engine, genre, lore sources, existing dialogue architecture, networking model, and supported platforms. Reuse existing project decisions; do not ask for information already available.

Create or update the NPC deliverables as appropriate:
- NPC identity, backstory, personality, motivations, voice, boundaries, and knowledge scope.
- Interaction tier and allowed action list.
- World-context and quest-awareness requirements.
- Memory policy, including what may and may not be persisted.
- Multilingual behavior for `id-ID`, `en`, `ko-KR`, `ja-JP`, and `zh-CN`, including glossary entries and natural localization.
- Structured dialogue request/response contracts and validation rules.
- Engine-specific integration notes or implementation, keeping Unity and Unreal separate.
- Test cases for lore grounding, language switching, memory, security, and fallback behavior.

Do not invent project canon. Treat the game server/engine as authoritative. Do not implement model-generated gameplay mutations without a strict allow-list and engine-side precondition checks. Keep secrets out of client builds. Label scaffolds and uncompiled code honestly.

Requested NPC: $ARGUMENTS
