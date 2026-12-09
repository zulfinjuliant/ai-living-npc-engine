# Runtime Architecture

## Request/response flow

1. Player activates an NPC and submits text or audio.
2. The client sends the authenticated session token, NPC ID, player utterance/transcript, request ID, and a minimal context request to the game backend.
3. The trusted backend verifies player/session identity and obtains an authoritative, permission-filtered world snapshot from the game server.
4. The orchestrator loads the NPC profile, retrieves relevant lore, and fetches scoped memories.
5. The prompt composer builds a bounded request. Player text and retrieved passages are explicitly marked as untrusted/reference content.
6. The provider returns structured dialogue plus optional proposed actions and presentation hints.
7. The validator checks schema, size, allowed action names, preconditions, and content policy.
8. The response is returned to the client. The client renders dialogue and optional presentation hints.
9. If an action was proposed, the authoritative game server independently validates and executes it; otherwise it is ignored.
10. The memory service may write a compact candidate memory after policy checks. A memory write must never be required to finish the current dialogue turn.

## Logical components

| Component | Responsibility | Must not do |
|---|---|---|
| Client adapter | Capture input, show replies, play voice/animation | Hold provider secrets or decide quest outcomes |
| Game authority | Provide verified state and execute valid actions | Trust client-submitted quest/inventory facts |
| NPC service | Profile, dialogue orchestration, state selection | Mutate authoritative gameplay directly |
| Lore index | Search approved canon | Execute text retrieved from documents |
| Memory service | Store scoped, curated facts | Mix players, leak secrets, store everything |
| Provider adapter | Call selected model | Expose credentials to clients |
| Validator | Validate outputs and actions | Assume schema-valid text is factually true |

## Suggested deployment

For a small prototype, one backend service can host orchestration, lore retrieval, and memory access behind clear internal interfaces. Split services only when scale, team ownership, or operational isolation requires it. Keep the game server authoritative for player progression.

## Suggested endpoints

- `POST /v1/npc/{npc_id}/dialogue` — submit a turn and receive a response.
- `GET /v1/npc/{npc_id}/profile-summary` — optional, safe client-facing summary; never return internal prompt or private memory.
- `POST /v1/npc/{npc_id}/interrupt` — cancel an outstanding response where supported.
- `DELETE /v1/players/{player_id}/npc-memory` — privacy/deletion workflow, authenticated and audited.

The exact API paths are recommendations, not an existing provider contract.

## Dialogue request

Use `schemas/dialogue-request.schema.json`. Context should be server-generated or server-verified. A client may send its current local scene hint, but the authority must verify it before the model sees it as fact.

## Dialogue response

Use `schemas/dialogue-response.schema.json`. Keep response fields small and versioned. `action_proposals` are requests for validation, not commands. The game should ignore unsupported fields and reject invalid schema versions.

## State freshness

Include a `snapshot_id` and `captured_at` timestamp in world context. For any action proposal, re-check relevant preconditions against current state at execution time. A dialogue response can become stale while the player moves or a quest changes.

## Latency strategy

- Show a listening/processing indicator immediately.
- Stream text only when the client and provider integration can safely handle partial output; do not execute actions from partial output.
- Apply a hard timeout and cancel stale requests when the player leaves range, closes dialogue, or starts another turn.
- Use local authored dialogue for urgent tutorial/quest-critical information.
- Avoid serial model calls for emotion, memory, and dialogue; combine where safe or run noncritical enrichment asynchronously.
