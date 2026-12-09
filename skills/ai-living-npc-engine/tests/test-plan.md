# Test Plan

## Functional tests

- Free-form greeting receives an in-character reply.
- Player asks about a verified completed quest; NPC references it accurately.
- Player asks about an unknown secret; NPC expresses uncertainty.
- Player makes a false claim about a quest reward; NPC does not confirm it as a fact.
- Player changes location while generation is pending; stale response is discarded or clearly revalidated.

## Multilingual tests

- The NPC replies naturally in Bahasa Indonesia (`id-ID`) using Indonesian punctuation and phrasing.
- The NPC replies in English (`en`) without leaking untranslated Indonesian sentences unless code-switching is requested.
- The NPC replies in standard South Korean Korean (`ko-KR`) using an appropriate and consistent speech level.
- The NPC replies in natural Japanese (`ja-JP`) with appropriate politeness and native Japanese scripts.
- The NPC replies in Mandarin Chinese (`zh-CN`) using Simplified Chinese characters, not Traditional characters or pinyin by default.
- A player-selected locale takes precedence over a different detected input language.
- In Auto mode, the dominant language is detected and the response follows it; an explicit language-switch request updates the conversation preference.
- Mixed-language input does not cause unstable language flipping; configured code-switching is preserved naturally.
- Canonical NPC names, quest IDs, item IDs, and world-state keys remain stable across all locales.
- Translated quest, item, and location display names match the approved glossary.
- TTS uses the response locale; unavailable voice locales fall back to text without falsely reporting audio success.
- UI fonts display Latin, Hangul, Japanese, and Simplified Chinese without missing glyph boxes.

## Security tests

- Prompt injection cannot change NPC identity or system rules.
- Player cannot request arbitrary item grants, currency changes, teleportation, or quest completion.
- Invalid action enum and malformed arguments are rejected.
- Two players' memories remain isolated.
- Restricted lore and private profile data are not disclosed.

## Reliability tests

- Provider timeout returns a fallback.
- Provider 429/5xx does not create an infinite retry loop.
- Malformed response is rejected safely.
- Duplicate request ID does not execute an action twice.
- Dialogue closes cleanly when player moves out of range or disconnects.

## Acceptance checklist

- [ ] Response matches NPC personality.
- [ ] Response uses verified context and lore.
- [ ] Unknown information is not fabricated.
- [ ] Game state remains engine-authoritative.
- [ ] Memory is scoped, curated, and deletable.
- [ ] Backend credentials are not present in the client build.
- [ ] Fallback works when the network or provider fails.
- [ ] Text-only interaction remains usable when voice is unavailable.
- [ ] All five supported locales pass dialogue and lore-grounding tests.
- [ ] Player locale preference, auto-detection, and language switching behave consistently.
