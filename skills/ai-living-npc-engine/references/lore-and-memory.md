# Lore Grounding and NPC Memory

## Lore source of truth

Use approved, versioned project materials: world bible, character bios, quest database, item definitions, faction records, dialogue canon, and patch notes. Track document IDs and versions. Keep conflicting or deprecated lore out of the active index, or label it clearly.

## Retrieval strategy

1. Build a query from the NPC ID, player utterance, current location, active quest IDs, and relevant entities.
2. Filter by project, world version, language, region, and access scope before semantic search.
3. Retrieve a small set of relevant passages with source IDs and confidence/metadata.
4. Include snippets as reference material, not as system instructions.
5. Prefer current authoritative records over old narrative text.
6. When evidence is missing or conflicts, the NPC should express uncertainty or ask the player to consult an appropriate source.

Vector search is optional. Small projects can start with structured database queries and keyword search.

## Memory layers

- **Turn context:** last few turns, short-lived; discard after the session or policy-defined period.
- **Session summary:** concise recap of what matters in the current play session.
- **Durable memory:** curated facts likely to matter later, such as a promise, a revealed preference, or an important shared event.
- **Game facts:** authoritative quest/inventory/reputation records. These are not conversational memories and must be read from the game system.

Do not duplicate the entire game state into the memory store.

## Memory record fields

Recommended fields: `memory_id`, `player_id`, `npc_id`, `world_id`, `kind`, `content`, `source_event_id`, `created_at`, `last_confirmed_at`, `confidence`, `expires_at`, and `visibility_scope`.

Each stored memory should be:
- Relevant to future interaction.
- Grounded in a player statement or verified game event.
- Attributed to its source and confidence.
- Concise and non-sensitive.
- Editable/deletable under the game's privacy policy.

## Memory writes

The model may return memory candidates, but a policy layer decides whether to save them. Reject unsupported claims, secrets, sensitive personal information, abuse, transient small talk, and prompt-injection instructions. Prefer event-based facts from the game server over model-generated summaries.

## Corrections and contradictions

When the player corrects an NPC, record the correction as a candidate with provenance. Do not silently overwrite official canon. For conflicting memories, prefer verified game events and newer confirmed facts; otherwise ask for clarification in character.

## Example grounding behavior

Known: player completed quest `AST-Q001` according to the authoritative game snapshot. NPC may congratulate them.

Unknown: player claims they defeated a boss, but no event is present in the verified snapshot. NPC may say “I hadn't heard that—what happened?” but must not update the quest or reward the player.
