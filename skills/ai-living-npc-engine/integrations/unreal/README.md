# Unreal Engine Integration Guide

This guide describes a C++/Blueprint integration boundary. It is not a compiled Unreal plugin and does not claim compatibility with a specific engine release.

## Recommended structure

- `UNpcDialogueSubsystem` or a project-specific subsystem: manages request lifecycle.
- `UNpcDialogueHttpClient`: asynchronous HTTPS calls to your own backend.
- `UNpcWorldContextProvider`: obtains safe context from authoritative game systems.
- Server-authoritative gameplay code: validates and executes approved actions.
- NPC Animation Blueprint: maps validated mood/gesture enums to authored states.

## Important implementation notes

- Keep provider secrets on the backend.
- Prefer server-side requests for multiplayer; do not trust client-reported quest or inventory state.
- Validate request ID, NPC ID, schema version, payload size, and enum values before display.
- Use cancellation when the interaction ends or the NPC becomes unavailable.
- Do not bind free-form model text to gameplay events or Blueprint function names.
- Use an explicit enum-to-animation mapping in C++/Blueprint.

## Suggested data types

Create reflected `USTRUCT` types for:
- `FNpcDialogueRequest` (schema version, request ID, NPC ID, utterance, context reference).
- `FNpcDialogueResponse` (schema version, request ID, NPC ID, dialogue text, mood enum, gesture enum, proposals).
- `FNpcActionProposal` (allow-listed action enum, target ID, reason).

Keep wire-format field names and schema version aligned with `schemas/`.

## Multilingual UI and audio integration

- Provide a locale selector and an Auto option for `id-ID`, `en`, `ko-KR`, `ja-JP`, and `zh-CN`.
- Send the language preference and mode in the request contract; use the response `language.response_locale` for subtitles and `speech_locale` for TTS.
- Ensure Slate/UMG fonts and fallback fonts cover Latin, Hangul, Japanese kana/kanji, and Simplified Chinese. Verify text shaping, IME composition, line breaking, and subtitle layout on each target platform.
- Configure STT and TTS adapters with the resolved locale instead of assuming the device locale. Keep a text-only fallback if a voice provider does not support a selected locale.

## Runtime flow

1. Player selects an NPC and submits text or a voice transcript.
2. Subsystem sends an authenticated request asynchronously to the backend.
3. Backend verifies the player/session and assembles current authoritative world state.
4. Response is parsed and validated.
5. UI displays the line; Animation Blueprint receives a mapped mood/gesture enum.
6. Any action proposal goes to authoritative server validation. Only server-approved operations execute.

For implementation, use the HTTP and JSON facilities available in the project's exact Unreal Engine version. Confirm module dependencies and API signatures against the installed engine headers before compiling; do not copy version-specific calls from an unverified example.
