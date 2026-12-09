# NPC Character Design

## Required character profile

For each conversational NPC, define:
- Stable identity: ID, display name, role, faction, home region.
- Personality: a few traits with operational descriptions, not only numeric sliders.
- Motivation: immediate goal, long-term goal, fear, conflict, and what may change them.
- Voice: vocabulary, sentence length, formality, humor, dialect policy, and phrases to avoid.
- Knowledge: what the NPC knows, suspects, misunderstands, and cannot know.
- Boundaries: topics the NPC avoids, secrets they protect, and when they defer to another character.
- Relationship rules: how trust/affinity changes, what evidence is required, and how quickly it may change.
- Game permissions: explicitly allowed action proposal types.

## Personality should affect behavior

Avoid vague instructions such as “be friendly.” Translate traits into observable dialogue behaviors. Example: `curious` means the NPC asks a relevant follow-up when the player introduces an unfamiliar detail; it does not mean asking a question every turn.

Traits must not override canon, safety, or action permissions. A hostile NPC can refuse to help, but cannot invent a gameplay penalty.

## Emotional continuity

Represent emotion as a small transient state (for example: calm, worried, amused, angry, relieved). Define triggers, intensity caps, decay, and allowed transitions. Do not let a single provocative player message permanently rewrite the NPC's personality. Emotion is a presentation and dialogue parameter, not proof of consciousness.

## Conversational behavior

- Respond to the player's actual point before changing topic.
- Use context naturally; do not recite the entire world snapshot.
- Ask a follow-up only when it makes the conversation more engaging or clarifies a necessary choice.
- Keep responses appropriate to the NPC's role and current situation.
- Use concise answers by default; expand when the player asks for detail.
- Remember meaningful details, but do not pretend to remember anything absent from the supplied memory.
- For unknown facts, acknowledge uncertainty in character.
- Do not make every response a quest hook or sales pitch.

## Relationship progression

Use explicit, tunable rules. Example: affinity is not simply “positive sentiment” from an LLM. The game computes relationship changes from validated events (quest help, gifts, betrayal, faction outcomes). The LLM may suggest a reaction label, but the game decides whether relationship values change.
