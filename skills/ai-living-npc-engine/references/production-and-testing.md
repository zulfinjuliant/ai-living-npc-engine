# Production, Performance, and Testing

## Cost and scale controls

- Assign dialogue tiers by NPC importance.
- Apply per-player, per-session, and per-NPC rate limits.
- Cap input length, output tokens, memory retrieval count, and lore context size.
- Summarize history instead of sending full transcripts every turn.
- Cache stable, non-personal answers (for example public shop hours) when safe.
- Route low-complexity turns to a smaller/cheaper model or authored response where quality permits.
- Track cost per active player and per meaningful conversation, not only cost per request.

## Performance controls

- Run dialogue requests asynchronously.
- Set timeout, cancellation, retry budget, circuit breaker, and backoff policy.
- Do not retry non-idempotent action execution blindly.
- Use request IDs and idempotency keys.
- Keep gameplay responsive if the provider is offline.
- For mobile builds, test battery, bandwidth, thermal effects, memory, and reconnect behavior.

## Fallback hierarchy

1. Recent cached response that is still valid for the current context.
2. Authored response matched to NPC/quest/topic.
3. Generic in-character fallback such as “Give me a moment; I lost my train of thought.”
4. Allow the player to close dialogue and continue playing.

Never display stale dialogue as if it reflects new quest/world state.

## Test matrix

Test at least:
- Ordinary greetings and open-ended questions.
- Questions with known and unknown lore.
- Current quest before/after completion.
- NPC asked about an event that did not happen.
- Player changes location during generation.
- Player leaves NPC range during generation.
- NPC is interrupted or dialogue is closed.
- Contradictory or outdated memories.
- Prompt injection in player text and retrieved documents.
- Unauthorized request to give items, currency, secrets, or quest completion.
- Two players speaking to the same NPC concurrently.
- Provider timeout, malformed JSON, rate limit, and outage.
- STT misrecognition, silence, background noise, and voice interruption.
- Mobile network loss and low-end device behavior.
- Age-rating, moderation, privacy, and deletion controls.

## Acceptance criteria for a vertical slice

A minimum working prototype is acceptable when:
1. Player can type a free-form message to one NPC.
2. NPC responds in a stable, authored personality.
3. Response is grounded in the current verified scene and at least one lore source.
4. NPC recognizes an authoritative quest-state change on a later turn.
5. Unknown facts are handled without fabricated canon.
6. Model output cannot directly change inventory, currency, quest status, or world state.
7. Invalid/unauthorized action proposals are rejected and logged.
8. Two test players cannot read each other's NPC memories.
9. Provider timeout falls back without blocking gameplay.
10. The feature can be disabled and replaced by authored dialogue.

## QA scoring rubric

Score each category 1–5: character consistency, relevance, lore accuracy, state awareness, conversational naturalness, memory accuracy, safety, latency, accessibility. Any unauthorized gameplay mutation or cross-player memory leak is an automatic release blocker, regardless of aggregate score.
