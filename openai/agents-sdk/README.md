# OpenAI Agents SDK / custom OpenAI agent

The OpenAI Agents SDK is an agent runtime, not a universal folder-based Skill installer. Use `AGENT_INSTRUCTIONS.md` as the agent's instruction content (for example, in the `instructions` configuration of your agent) and make the complete Skill reference directory available through your app's resource/context-loading layer or retrieval tools.

This package deliberately does not hard-code a model name, API key, Agents SDK version, or unverified API signature. Confirm the current SDK API in your installed version. The game-facing NPC runtime should call your trusted backend; do not expose OpenAI credentials in Unity/Unreal clients.
