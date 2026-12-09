\
#!/usr/bin/env python3
"""Structural validator for the AI Living NPC Engine Claude Code plugin."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def markdown_links(text: str):
    # Basic relative Markdown links; ignore URLs, anchors, and mailto links.
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        target = target.strip().split()[0].strip("<>")
        if not target or re.match(r"(?:[a-z]+:)?//", target) or target.startswith(("#", "mailto:")):
            continue
        yield target.split("#", 1)[0]


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    manifest_path = root / ".claude-plugin" / "plugin.json"
    if not manifest_path.is_file():
        fail(f"Missing {manifest_path.relative_to(root)}")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Invalid plugin.json: {exc}")
    for key in ("name", "version", "description"):
        if not isinstance(manifest.get(key), str) or not manifest[key].strip():
            fail(f"plugin.json must contain non-empty string '{key}'")

    skill_path = root / "skills" / "ai-living-npc-engine" / "SKILL.md"
    if not skill_path.is_file():
        fail("Missing skills/ai-living-npc-engine/SKILL.md")
    skill_text = skill_path.read_text(encoding="utf-8")
    if not skill_text.startswith("---\n"):
        fail("SKILL.md must begin with YAML frontmatter")
    end = skill_text.find("\n---\n", 4)
    if end < 0:
        fail("SKILL.md frontmatter closing delimiter not found")
    frontmatter = skill_text[4:end]
    for key in ("name:", "description:"):
        if key not in frontmatter:
            fail(f"SKILL.md frontmatter missing {key[:-1]}")

    required = [
        "references/multilingual-dialogue.md",
        "references/architecture.md",
        "schemas/dialogue-request.schema.json",
        "schemas/dialogue-response.schema.json",
        "integrations/unity/README.md",
        "integrations/unreal/README.md",
    ]
    for rel in required:
        if not (skill_path.parent / rel).is_file():
            fail(f"Missing required Skill resource: {rel}")

    for command in ("create-npc.md", "audit-npc-system.md", "scaffold-npc-runtime.md"):
        p = root / "commands" / command
        if not p.is_file():
            fail(f"Missing command: commands/{command}")
        if not p.read_text(encoding="utf-8").startswith("---\n"):
            fail(f"Command {command} must start with YAML frontmatter")

    checked = 0
    for md in root.rglob("*.md"):
        # Skip symlinks and marketplace sample links that intentionally refer to external repo placement.
        if md.is_symlink():
            continue
        body = md.read_text(encoding="utf-8")
        for target in markdown_links(body):
            if not target:
                continue
            resolved = (md.parent / target).resolve()
            # Resolve relative links that remain within this plugin package.
            try:
                resolved.relative_to(root)
            except ValueError:
                continue
            if not resolved.exists():
                fail(f"Broken Markdown link in {md.relative_to(root)}: {target}")
            checked += 1

    # Parse all JSON and YAML-as-text JSON templates. YAML NPC template is not parsed here.
    json_count = 0
    for p in root.rglob("*.json"):
        try:
            json.loads(p.read_text(encoding="utf-8"))
            json_count += 1
        except Exception as exc:
            fail(f"Invalid JSON in {p.relative_to(root)}: {exc}")

    print(f"OK: plugin manifest, Skill entrypoint, commands, required resources, {json_count} JSON files, and {checked} local Markdown links checked.")
    print("Note: This does not replace loading the plugin in Claude Code or running game-engine integration tests.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
