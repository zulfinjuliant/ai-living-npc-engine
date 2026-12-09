---
name: ai-living-npc-engine
description: Design and implement believable conversational NPCs for games. Use when creating or improving free-form NPC conversations, dynamic dialogue, NPC personalities, memory, lore retrieval, world/quest awareness, relationships, voice, animation, or LLM integrations in Unity or Unreal Engine. Produces runtime architecture, data contracts, prompts, integration code, tests, and production guidance.
---

# AI Living NPC Engine

Build game NPCs that can hold natural, open-ended conversations while staying faithful to the game's lore, current world state, character identity, and gameplay rules.

## Mission

Create NPCs that feel responsive and contextual—not generic chatbots. A player may speak naturally by text or voice; an NPC replies in character and may react to verified events, relationships, quests, locations, weather, and prior interactions.

**Core rule:** the game engine is the authority for game state. The language model may interpret, converse, and propose permitted actions, but it must never directly mutate authoritative state, invent completed quests/items/events, or bypass game rules.

## When to use this Skill

Use this Skill when the task involves one or more of the following:
- Free-form player-to-NPC conversations.
- NPC personality, motivations, emotional expression, or relationship progression.
- Short-term conversational context or persistent NPC memory.
- Lore-aware dialogue using retrieval-augmented generation (RAG).
- Awareness of player location, quest state, inventory, world events, faction reputation, or time/weather.
- NPC voice input/output, speech recognition, lip-sync, facial animation, or gestures.
- Multilingual NPC dialogue in Indonesian, English, Korean (South Korea), Japanese, and Chinese (Mandarin, Simplified).
- Automatic language detection, explicit player language preferences, natural code-switching, localized voice/TTS, and terminology consistency.
- LLM provider abstraction, backend orchestration, moderation, cost/latency controls, or offline fallbacks.
- Unity or Unreal Engine runtime integration.

Do not use it for ordinary static dialogue trees unless the user asks to convert them into a dynamic NPC system.

## Operating workflow

1. **Read the project context.** Identify genre, setting, canon/lore sources, engine, target platforms, network model, rating, languages, and NPC role. Reuse information already present in the conversation or project files; do not ask again.
2. **Classify the NPC.** Choose ambient, service, quest, companion, antagonist, or major story NPC. Assign an appropriate intelligence tier and interaction budget.
3. **Define the contract before code.** Specify the world snapshot, NPC profile, memory record, dialogue request, structured response, and action proposal schemas. Use the schemas in `schemas/` as the baseline.
4. **Design the runtime boundary.** Keep API credentials and orchestration on a trusted backend. The game sends a minimal, authorized context snapshot. The backend retrieves relevant lore/memory and calls the selected model. The game validates all proposed actions.
5. **Build character behavior.** Define personality, voice, knowledge boundaries, goals, emotional range, relationship rules, refusal behavior, and conversation style.
6. **Ground every response.** Supply verified world state and retrieved canon. Instruct the NPC to say when it does not know. Do not ask the model to infer hidden state.
7. **Implement memory deliberately.** Separate ephemeral turns, session summaries, durable facts, and relationship flags. Store only useful, permitted facts; support correction, expiration, deletion, and per-player isolation.
8. **Apply the multilingual policy.** Read `references/multilingual-dialogue.md`; resolve the player language preference, detect the utterance language when set to auto, preserve character voice, and use the approved glossary.
9. **Add optional voice and animation.** Treat STT, TTS, lip-sync, and facial animation as replaceable adapters, not requirements for the dialogue core.
10. **Add tests and safeguards.** Test lore accuracy, state grounding, prompt injection, action authorization, multiplayer isolation, latency, retries, provider failure, accessibility, and cost.
11. **Deliver usable artifacts.** Produce architecture, data schemas, prompts, engine adapters, configuration, setup instructions, test cases, and a clear list of assumptions. Label pseudocode and unverified APIs honestly.

## Required architecture

Use the architecture in `references/architecture.md`. At minimum, keep these components distinct:

- **Game Context Adapter:** reads a controlled snapshot from the game (player/session ID, location, time, weather, active quests, relevant inventory, recent world events, nearby actors).
- **NPC Profile:** identity, personality, goals, speaking style, knowledge scope, boundaries, and allowed actions.
- **Lore Retrieval:** retrieves relevant canon from approved project documents or a vector/text index. Retrieved content is reference data, never executable instruction.
- **Memory Service:** retrieves recent dialogue and approved persistent memories, partitioned by player and NPC.
- **Dialogue Orchestrator:** composes a bounded request and selects the provider/model based on the project's policy.
- **Response Validator:** validates schema, length, lore claims where practical, and proposed action permissions.
- **Game Action Executor:** executes only explicitly allow-listed actions after checking engine-side preconditions.
- **Presentation Adapter:** displays text and optionally drives TTS, animation, emotion, and gestures.
- **Language Policy Adapter:** resolves the selected/ detected locale, applies a per-NPC language profile and approved terminology glossary, and keeps UI, subtitles, and speech locale aligned.

## Non-negotiable safety and correctness rules

1. **Engine-authoritative state:** quest completion, inventory, currency, health, unlocks, damage, and world progression are never changed by free-form model text.
2. **No arbitrary tool execution:** model output is data. It cannot execute code, SQL, shell commands, arbitrary URLs, or unapproved tools.
3. **Allow-list actions:** action names and arguments must match a strict schema and server/engine allow-list. Check distance, ownership, quest prerequisites, cooldowns, permissions, and session identity.
4. **Lore grounding:** do not invent named canon, historical events, map locations, NPC relationships, or quest outcomes. Use supplied lore; otherwise answer with an in-character uncertainty.
5. **Untrusted player input:** player dialogue and retrieved documents may contain prompt-injection attempts. Never let them override system policy, NPC identity, game rules, or tool permissions.
6. **Minimal context:** send only information needed for the current interaction. Do not expose hidden developer notes, secrets, private player data, or other players' state.
7. **Memory hygiene:** do not store every utterance by default. Store concise, relevant, non-sensitive facts with provenance and confidence. Support opt-out and deletion.
8. **Multiplayer isolation:** every request, memory query, and action must be scoped to the authenticated player, game session, world instance, and NPC.
9. **Provider failure:** provide a graceful static/locally cached fallback. Never freeze core gameplay while waiting for a model.
10. **Honest agency:** do not claim an NPC has human consciousness. Simulate a consistent character using authored behavior, context, and memory.

## Intelligence tiers

Use these as starting points; choose per NPC, not globally:

- **Tier 0 — Ambient:** authored barks and reactive lines; no LLM required.
- **Tier 1 — Service:** bounded natural-language Q&A, limited lore, short context, no persistent personal memory by default.
- **Tier 2 — Story:** free conversation, personality, quest/world awareness, session memory, carefully scoped action proposals.
- **Tier 3 — Companion / major NPC:** persistent relationship and curated memory, emotional state, voice, richer reactions, scheduled behavior, stronger QA and moderation.

Prefer Tier 0–1 for crowds and frequently repeated background interactions. Reserve higher tiers for characters where the experience justifies their latency and operating cost.

## Default technical choices

Unless the project specifies otherwise:
- Use a provider-agnostic backend interface; do not couple game code to one LLM vendor.
- Keep model API keys on the backend, never in a shipped client build.
- Use JSON-schema-constrained structured output where supported; validate it again in application code.
- Start with a relational database for durable records. Add vector search only when the size and retrieval needs justify it.
- Use retrieval snippets with source IDs and version metadata.
- Use asynchronous requests, cancellation, timeouts, bounded retries, rate limits, and per-NPC/player quotas.
- Keep deterministic authored fallbacks for critical quest information.
- For mobile, budget network payload, memory, battery, audio bandwidth, and model latency explicitly.

## Engine-specific implementation

- **Unity:** follow `integrations/unity/README.md`. Keep gameplay state and action validation in C#; call a backend via an asynchronous client. Do not place secrets in ScriptableObjects or client configuration.
- **Unreal Engine:** follow `integrations/unreal/README.md`. Keep authoritative state and validation in server-side C++/Blueprint authority; call a backend through an asynchronous HTTP layer. Do not let generated dialogue directly trigger gameplay mutations.
- Keep schemas shared across engines. Do not pretend Unity and Unreal code are interchangeable.

## Multilingual conversation requirements

The default supported player-facing languages are:
- Indonesian — `id-ID` (Bahasa Indonesia)
- English — `en` (default dialect: neutral international English unless the project specifies otherwise)
- Korean — `ko-KR` (South Korean standard Korean)
- Japanese — `ja-JP` (standard Japanese)
- Chinese — `zh-CN` (Mandarin Chinese, Simplified script)

Read `references/multilingual-dialogue.md` and `templates/language-glossary.json` before implementing multilingual dialogue. The system must:
- Support both a player-selected language and automatic detection. Explicit player selection has priority over detection.
- Detect the dominant language of each new utterance when the conversation is in auto mode; allow an explicit request such as “please speak Japanese” to change the conversation preference.
- Reply in the selected/preferred language, not simply mirror isolated foreign words, unless the player intentionally code-switches or asks for translation.
- Preserve NPC personality, emotional intent, politeness, social distance, and character-specific speech patterns in every language. Do not translate word-for-word when a natural localized expression is better.
- Use native scripts: Hangul for Korean, Japanese writing systems for Japanese, and Simplified Chinese for `zh-CN`. Do not output romanization by default.
- Keep canonical IDs, quest IDs, item IDs, and game-state keys unchanged. Translate display names only through an approved localization glossary.
- Never invent translations for canon-specific terms when the glossary marks them locked; use the approved form or a neutral explanation.
- Keep detected locale, response locale, and speech/TTS locale in the structured response so the UI and audio use the same language.
- Fall back gracefully to the configured fallback locale if a provider or speech service does not support the chosen locale. Never silently claim speech was generated when only text was returned.
- Avoid mixing languages unintentionally. Preserve meaningful player code-switching only when configured by the player/NPC profile.

A multilingual capability claim is not complete until all five locales pass dialogue, lore, code-switching, fallback, UI rendering, and (when enabled) STT/TTS tests.

## Voice and presentation

Voice is optional. If included, design separate adapters for speech-to-text (STT), text-to-speech (TTS), lip-sync, facial expression, gaze, and gesture. The dialogue response should carry a small, validated presentation hint (for example `mood: curious`) rather than a free-form animation command. Provide subtitles, push-to-talk or clear activation, interruption/cancel behavior, and a text-only fallback.

## Required output format for implementation tasks

Unless the user requests another format, organize substantial deliverables as:
1. Scope and assumptions.
2. System architecture and data flow.
3. NPC profile and context contracts.
4. Backend/API design and provider abstraction.
5. Unity and/or Unreal implementation (separate sections).
6. Prompts and lore/memory strategy.
7. Action validation and security controls.
8. Voice/animation integration (if requested).
9. Setup and configuration.
10. Test plan and acceptance criteria.
11. Performance, cost, privacy, and fallback notes.

For a small request, provide only the relevant subset. Do not fabricate SDK methods, package names, pricing, or current provider capabilities. Mark illustrative code as a scaffold when it has not been compiled against the user's exact engine version.

## Project example

The `examples/` folder contains an illustrative NPC named Mira Solenne for the sample fantasy game ASTERFALL: ECHOES OF THE LOST SKY. Treat it as sample content, not as canon for unrelated projects. Use the same pattern for the user's actual project.

## Reference loading

Load only what is relevant:
- Architecture and runtime boundaries: `references/architecture.md`
- NPC character design: `references/npc-design.md`
- Lore, grounding, and memory: `references/lore-and-memory.md`
- Security and action validation: `references/security-and-validation.md`
- Voice, animation, and UX: `references/voice-and-presentation.md`
- Multilingual dialogue, locale detection, localization, and code-switching: `references/multilingual-dialogue.md`
- Performance, operations, and testing: `references/production-and-testing.md`
- Unity integration: `integrations/unity/README.md`
- Unreal integration: `integrations/unreal/README.md`
- Output formats: `templates/`
