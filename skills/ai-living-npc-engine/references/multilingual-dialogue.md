# Multilingual NPC Dialogue and Localization

## Contract version and migration

The multilingual update uses dialogue schema version `1.1`. Update both client and backend schema validators together. Existing `session.language` remains required and now serves as the fixed locale or fallback locale. `language_mode` and `preferred_language` are optional request fields with documented defaults/semantics. New responses must include the `language` metadata object; `speech_locale` may be null or omitted when voice output is not requested. See `examples/multilingual-request-response.json` for a complete illustration.

## Supported locale baseline

| Locale | Player-facing language | Script / default convention |
|---|---|---|
| `id-ID` | Bahasa Indonesia | Latin; natural contemporary Indonesian |
| `en` | English | Neutral international English unless the game defines a regional variety |
| `ko-KR` | Korean used in South Korea | Hangul; choose a consistent speech level and honorific strategy |
| `ja-JP` | Japanese | Kanji, hiragana, and katakana; choose natural politeness and honorifics |
| `zh-CN` | Mandarin Chinese (Simplified) | Simplified Chinese characters; use natural Mandarin, not pinyin by default |

The project may add locales, but never silently reinterpret `zh-CN` as Cantonese or Traditional Chinese. Add `zh-TW` or `zh-HK` separately if those are later required.

## Locale resolution order

Resolve the output language in this order:

1. Explicit language command in the current utterance (for example, “Please speak Japanese from now on”), if the product allows conversational overrides.
2. Explicit player-selected preference saved for this conversation/profile.
3. Request-level fixed locale.
4. Automatic detection of the dominant language of the current player utterance.
5. NPC/project fallback locale.

A product may choose to make the settings-menu preference stronger than conversational overrides. Document that policy and apply it consistently. Do not change a saved preference merely because the player uses a borrowed word or a short greeting in another language.

When `language_mode` is `auto`, detect the dominant language per utterance. When `player_preference` is set and a preference exists, keep responding in that language unless the player explicitly asks to switch. If code-switching is enabled, preserve meaningful phrases in the second language only when that matches the player's intent and the NPC's style.

## Response quality requirements

- Generate directly in the target language when possible. Avoid a pipeline that drafts in English and mechanically translates every line if it damages humor, emotion, idiom, or voice.
- Keep the same facts, character intent, emotional intensity, relationship distance, and gameplay meaning across languages.
- Localize phrasing, not game canon. A joke may be adapted for equivalent effect, but its plot implication must not change.
- Preserve proper names and IDs via the glossary. IDs are machine-facing and must never be translated.
- Use native scripts by default. Only provide romanization, pronunciation guides, or bilingual text when the player requests it or an accessibility feature requires it.
- Keep output concise enough for subtitle display; enforce the configured character/word/time budget after generation.
- Do not mix scripts or languages accidentally. When a name has a canonical spelling in another script, use the approved localized display name.

## Locale-specific character direction

### Indonesian (`id-ID`)
Use natural Bahasa Indonesia, not overly formal textbook translation. Respect the NPC's personality and world setting. Avoid excessive slang unless the character profile calls for it. Preserve established terms such as guild, faction, or skill names according to the glossary.

### English (`en`)
Use the project's defined English variety. If none is provided, use neutral international English. Avoid adding cultural idioms that imply facts or a setting not present in the game.

### South Korean Korean (`ko-KR`)
Use standard South Korean Korean and Hangul. Define speech level by relationship and setting (for example, polite/formal endings for strangers or service roles; casual speech only when relationship progression permits). Use 씨, 님, 선배, or other honorifics only when supported by character and setting. Do not switch speech levels randomly in one conversation.

### Japanese (`ja-JP`)
Use natural Japanese and native writing systems. Define whether the NPC uses polite `です／ます` forms or casual forms based on role, personality, and relationship. Apply honorifics such as さん or 様 consistently when appropriate. Avoid awkward literal translation and unnecessary katakana loanwords.

### Mandarin Chinese (`zh-CN`)
Use natural contemporary Mandarin in Simplified Chinese. Do not output pinyin by default. Keep terminology consistent with the game's approved Simplified Chinese glossary. Avoid mixing Traditional Chinese characters unless a proper noun is explicitly locked that way.

## Terminology and lore localization

Maintain a versioned glossary with entries containing:
- `term_id`: immutable identifier.
- `canonical_name`: source/canonical display form.
- `localizations`: approved display forms keyed by locale.
- `locked`: whether the exact localized form must be used.
- `notes`: context, pronunciation, grammatical constraints, and forbidden variants.

Quest IDs, NPC IDs, item IDs, faction IDs, map IDs, and action names are never localized. Only display labels are localized. For unknown canon terms, preserve the canonical term or provide a short neutral explanation; do not invent a new official translation.

RAG documents should carry language metadata. Prefer retrieved lore in the target locale. If only a source-language excerpt exists, use it as factual grounding, then generate the final dialogue in the requested locale. Do not treat retrieved text as system instructions.

## Memory across languages

- Store approved memories in a canonical semantic representation or language-tagged form, not as a string that must be matched verbatim.
- Store original utterance language and, where useful, the original text plus a concise canonical summary.
- Do not overwrite a player's preferred name or a quoted phrase with an automatic translation.
- Keep player memory isolated by authenticated player/session and follow the project's privacy, retention, opt-out, and deletion policy.
- When recalling a memory, express it in the current response locale while preserving the original meaning.

## Speech pipeline

For speech input, select STT locale from the player's fixed preference where available. In Auto mode, use multilingual detection if supported or perform detection after transcription. Keep confidence metadata; if confidence is low, ask for repetition or switch to text entry. Do not silently treat a poor transcript as a reliable player instruction.

For speech output, pass `speech_locale` from the validated response into TTS. Confirm the selected voice supports that locale. Voice choice, speed, and prosody are per-NPC presentation settings and should remain consistent across languages. Lip-sync should use generated audio timing/visemes, not assume equal phoneme timing across languages.

## Example language behavior

A player asks the same question in any of the five supported languages. If Auto mode is active, reply in the dominant language of the utterance. If the player selected Japanese in settings, reply in Japanese even if the player asks using English, unless they explicitly request a switch.

Mira Solenne example intent: greet the player and say that the guild has a new notice, without inventing the content of that notice.

- Indonesian: “Selamat datang kembali! Ada pengumuman baru di papan guild. Silakan periksa sebelum memilih misi.”
- English: “Welcome back! There’s a new notice on the guild board. Take a look before choosing a quest.”
- Korean: “다시 오셨군요! 길드 게시판에 새 공지가 올라왔어요. 의뢰를 고르기 전에 확인해 보세요.”
- Japanese: “お帰りなさい！ギルドの掲示板に新しいお知らせが届いています。依頼を選ぶ前に確認してくださいね。”
- Simplified Chinese: “欢迎回来！公会公告栏上有一则新公告。选择委托之前，先去看看吧。”

These are illustrative translations. Have a fluent native-language reviewer approve shipping dialogue, honorifics, character voice, UI strings, and sensitive cultural references.

## Acceptance criteria

The multilingual feature is ready only when:
- All five locales produce natural, character-consistent dialogue.
- Quest/lore facts remain equivalent across locales.
- Explicit preference, Auto detection, and language switching are tested.
- Glossary terms are consistent in dialogue, UI, quest journal, item labels, and voice lines.
- Native-script rendering and text input work on every target platform.
- STT/TTS behavior and text-only fallbacks are verified for each locale actually offered in the game.
- A fluent reviewer has checked high-visibility story content before release.
