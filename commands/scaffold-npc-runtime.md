---
description: Plan and scaffold a secure runtime bridge for conversational NPCs
argument-hint: "[Unity, Unreal, or both] [optional: backend/provider]"
---

Use the `ai-living-npc-engine` Skill to plan or scaffold a runtime bridge for conversational NPCs in the current game repository.

Inspect the existing project first. Propose the smallest vertical slice that can be tested end-to-end. Keep the following responsibilities separate:
- Game engine adapter: collects a minimal, authorized world snapshot and validates any action proposal.
- Trusted backend: authenticates the player/session, retrieves relevant lore and memory, applies rate limits, and calls the configured model provider.
- Dialogue model: generates in-character text and schema-constrained suggestions only.
- Memory/lore stores: apply player/NPC scoping, retention, provenance, and deletion policy.
- Presentation adapter: subtitles, optional STT/TTS, lip-sync, and facial/gesture hints.

Support Indonesian, English, South Korean Korean, Japanese, and Simplified Chinese. Provide text-only fallback if speech services are unavailable. Keep provider API keys on the backend. Do not use MCP as a substitute for the game's runtime bridge; MCP may assist development workflows but is not the shipped game's dialogue transport by itself.

Before editing files, state the files to be created or changed and the chosen minimal scope. Then implement the scaffold, tests, configuration examples, and setup notes. Never fabricate SDK methods or claim compilation without running it.

Target: $ARGUMENTS
