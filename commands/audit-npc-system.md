---
description: Audit an existing conversational NPC system for quality, safety, and game-world consistency
argument-hint: "[NPC, feature, files, or subsystem to audit]"
---

Use the `ai-living-npc-engine` Skill to audit the requested NPC implementation. Inspect the relevant code, prompts, schemas, lore retrieval, memory handling, engine bridge, and tests before drawing conclusions.

Evaluate at least the applicable areas below:
1. Lore and world-state grounding; the model must not fabricate quest, inventory, or event state.
2. NPC character consistency, knowledge boundaries, and believable dialogue.
3. Five-language behavior (`id-ID`, `en`, `ko-KR`, `ja-JP`, `zh-CN`), native script, locale selection, glossary, and code-switching.
4. Memory minimization, provenance, player isolation, retention, correction, and deletion.
5. Structured output validation, action allow-list, server authority, prompt-injection resistance, and secret handling.
6. Latency, cancellation, retries, quotas, cost, offline/static fallback, and accessibility.
7. Unity/Unreal authority boundaries and multiplayer isolation.

Return findings grouped by severity with file/line evidence when available. Separate confirmed defects from risks and recommendations. Do not claim a test passed unless you actually ran it.

Audit target: $ARGUMENTS
