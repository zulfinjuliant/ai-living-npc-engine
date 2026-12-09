#!/usr/bin/env python3
"""Structural validation for the multi-platform AI Living NPC Engine package."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def check(ok: bool, message: str) -> None:
    if not ok:
        raise SystemExit(f"FAIL: {message}")
    print(f"[OK] {message}")

def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
    expected = [
        ".claude-plugin/plugin.json",
        "skills/ai-living-npc-engine/SKILL.md",
        "commands/create-npc.md",
        ".agents/skills/ai-living-npc-engine/SKILL.md",
        ".github/copilot-instructions.md",
        ".github/instructions/ai-living-npc-engine.instructions.md",
        ".github/skills/ai-living-npc-engine/SKILL.md",
        "openai/agents-sdk/AGENT_INSTRUCTIONS.md",
        "openai/chatgpt/PROJECT_INSTRUCTIONS.md",
        "scripts/install.py",
    ]
    for rel in expected:
        check((root / rel).is_file(), f"Required integration file exists: {rel}")

    manifest = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    check(all(isinstance(manifest.get(k), str) and manifest[k].strip() for k in ("name", "version", "description")),
          "Claude plugin manifest has required metadata")

    canonical = (root / "skills/ai-living-npc-engine/SKILL.md").read_text(encoding="utf-8")
    check(canonical.startswith("---\n") and "\nname: ai-living-npc-engine\n" in canonical and "\ndescription:" in canonical,
          "Canonical Skill has YAML frontmatter and required fields")
    check(canonical == (root / ".agents/skills/ai-living-npc-engine/SKILL.md").read_text(encoding="utf-8"),
          "Codex Skill entrypoint matches canonical Skill")
    check(canonical == (root / ".github/skills/ai-living-npc-engine/SKILL.md").read_text(encoding="utf-8"),
          "Copilot Skill entrypoint matches canonical Skill")

    json_files = list(root.rglob("*.json"))
    for path in json_files:
        json.loads(path.read_text(encoding="utf-8"))
    check(True, f"All {len(json_files)} JSON files parse successfully")

    # Check expected locale coverage in schemas and key integration docs.
    locale_text = "\n".join((root / p).read_text(encoding="utf-8") for p in [
        "skills/ai-living-npc-engine/references/multilingual-dialogue.md",
        "openai/agents-sdk/AGENT_INSTRUCTIONS.md",
        "openai/chatgpt/PROJECT_INSTRUCTIONS.md",
    ])
    for locale in ("id-ID", "en", "ko-KR", "ja-JP", "zh-CN"):
        check(locale in locale_text, f"Multilingual locale present: {locale}")

    # Check installer syntax without executing installs.
    compile((root / "scripts/install.py").read_text(encoding="utf-8"), "scripts/install.py", "exec")
    check(True, "Installer Python syntax is valid")
    print("\nPASS: structural package validation completed. This does not replace actual IDE/client loading or game runtime tests.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
