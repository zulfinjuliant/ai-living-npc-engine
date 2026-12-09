# OpenAI Codex Installation

This package includes the standard Agent Skill folder at the repository path `.agents/skills/ai-living-npc-engine/`.

1. Copy `.agents/skills/ai-living-npc-engine/` into the same path in your game repository.
2. Ensure Agent Skills are enabled in your Codex environment/version.
3. Ask Codex to use `ai-living-npc-engine` for NPC design, implementation, review, or testing.
4. The Skill entry point is `SKILL.md`; detailed references are loaded from the adjacent folders only when relevant.

This is a reusable instruction Skill, not an OpenAI-hosted runtime NPC service. The shipped game still needs its own authenticated backend/runtime integration and configured model provider.
