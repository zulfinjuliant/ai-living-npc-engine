# Unity Integration Guide

This is an integration scaffold, not a compiled package. Adapt namespaces, serialization, authentication, and networking to the Unity version and backend used by the project.

## Recommended structure

- `NpcDialogueController`: UI/input state and request lifecycle.
- `NpcDialogueClient`: asynchronous HTTP client to your own backend.
- `NpcContextProvider`: reads only approved local display hints; authoritative context is verified server-side.
- `NpcActionValidator`: game/server-owned action validation.
- `NpcPresentationDriver`: maps mood/gesture enums to authored Animator states.

## Important implementation notes

- Never include LLM API keys in the Unity client, ScriptableObjects, Addressables, or remote config shipped to players.
- Use HTTPS and authenticated player/session tokens.
- Cancel outstanding requests when dialogue closes or the NPC interaction becomes invalid.
- Parse the response into typed DTOs and validate version, request ID, NPC ID, field lengths, and enum values.
- Do not call `GiveItem`, `CompleteQuest`, or similar from `dialogue_text` or an untrusted proposal.
- Execute actions only through the authoritative game server after validation.

## Minimal C# DTO scaffold

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public sealed class NpcDialogueResponse
{
    public string schema_version;
    public string request_id;
    public string npc_id;
    public string dialogue_text;
    public string mood;
    public string gesture_hint;
    public List<NpcActionProposal> action_proposals;
}

[Serializable]
public sealed class NpcActionProposal
{
    public string action_type;
    public string target_id;
    public string reason;
}

public sealed class NpcPresentationDriver : MonoBehaviour
{
    [SerializeField] private Animator animator;

    public void ApplyValidatedPresentation(string mood, string gesture)
    {
        if (animator == null) return;

        // Map only known enum values to authored animator parameters/states.
        switch (mood)
        {
            case "happy": animator.SetTrigger("Mood_Happy"); break;
            case "concerned": animator.SetTrigger("Mood_Concerned"); break;
            case "curious": animator.SetTrigger("Mood_Curious"); break;
            case "sad": animator.SetTrigger("Mood_Sad"); break;
            case "relieved": animator.SetTrigger("Mood_Relieved"); break;
            case "angry": animator.SetTrigger("Mood_Angry"); break;
            case "amused": animator.SetTrigger("Mood_Amused"); break;
            default: animator.SetTrigger("Mood_Neutral"); break;
        }

        // Gesture mapping should use an explicit allow-list as well.
        if (gesture == "nod") animator.SetTrigger("Gesture_Nod");
        else if (gesture == "wave") animator.SetTrigger("Gesture_Wave");
        else if (gesture == "shrug") animator.SetTrigger("Gesture_Shrug");
    }
}
```

## Multilingual UI and audio integration

- Expose a player language selector for `id-ID`, `en`, `ko-KR`, `ja-JP`, and `zh-CN`, plus an optional Auto mode.
- Pass `session.language`, `language_mode`, `preferred_language`, and `allow_code_switching` according to `schemas/dialogue-request.schema.json`.
- Render dialogue using a font asset/fallback chain that covers Latin, Hangul, Japanese kana/kanji, and Simplified Chinese glyphs. Test line wrapping, IME input, truncation, and subtitle safe areas on PC and mobile.
- Read `language.response_locale` for subtitles and `speech_locale` for TTS. Do not infer TTS locale from the operating-system locale.
- Keep STT locale selection aligned with the configured or detected player language. If speech recognition is uncertain, ask the player to repeat or offer text input instead of silently translating.

## Suggested client request lifecycle

1. Create a unique request ID.
2. Send the utterance to your authenticated game backend.
3. Await response with cancellation token and timeout.
4. Verify request ID and NPC ID match the active interaction.
5. Validate the response DTO and render dialogue.
6. Pass only allow-listed presentation enums to the animator.
7. Forward action proposals to the trusted game server for independent validation, if the project enables actions at all.

Use the project's supported HTTP stack (for example `UnityWebRequest`) and serializer. The code above intentionally does not assume a specific networking package or backend API implementation.
