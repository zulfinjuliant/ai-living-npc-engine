# Voice, Animation, and Presentation

## Replaceable pipeline

Optional voice pipeline:

`microphone -> voice activity detection / push-to-talk -> speech-to-text -> dialogue service -> text response -> text-to-speech -> audio playback`

Presentation can consume validated `mood`, `gesture_hint`, and `speaking_style` enums from the response. Map these enums locally to authored animation state machines, facial blend shapes, gaze targets, and lip-sync.

## UX requirements

- Provide push-to-talk or a clear microphone activation affordance.
- Show when the microphone is active and when audio is being sent.
- Allow cancel, interrupt, retry, and text-only fallback.
- Display subtitles and support adjustable text speed/size.
- Handle noisy environments and STT uncertainty; ask for clarification rather than guessing.
- Avoid triggering voice capture while the player is not interacting with the NPC.
- Do not block movement or combat unless the design explicitly enters a dialogue mode.

## Voice identity

Voice selection must fit character age presentation, personality, language, setting, and content rating. Use licensed/authorized voices. Do not clone a real person's voice without appropriate permission. Keep pronunciation dictionaries for invented names and locations.

## Animation contract

Use a small enum such as `neutral`, `happy`, `concerned`, `angry`, `curious`, `sad`, `relieved`. The game maps this to authored animation assets. Never allow model output to specify arbitrary asset paths, animation graph nodes, or executable animation commands.
