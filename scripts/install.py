#!/usr/bin/env python3
"""Install AI Living NPC Engine instructions into supported agent project layouts."""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER_START = "<!-- BEGIN AI-LIVING-NPC-ENGINE -->"
MARKER_END = "<!-- END AI-LIVING-NPC-ENGINE -->"


def copy_dir(src: Path, dst: Path, force: bool) -> None:
    if not src.is_dir():
        raise FileNotFoundError(f"Package source directory missing: {src}")
    if dst.exists() and any(dst.iterdir()) and not force:
        raise FileExistsError(f"Destination already contains files: {dst}. Use --force to merge/overwrite.")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst, dirs_exist_ok=True)
    print(f"[OK] Copied {src.relative_to(ROOT)} -> {dst}")


def copy_file(src: Path, dst: Path, force: bool) -> None:
    if not src.is_file():
        raise FileNotFoundError(f"Package source file missing: {src}")
    if dst.exists() and not force:
        if dst.read_bytes() == src.read_bytes():
            print(f"[SKIP] Already installed: {dst}")
            return
        raise FileExistsError(f"File already exists: {dst}. Use --force to overwrite.")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    print(f"[OK] Copied {src.relative_to(ROOT)} -> {dst}")


def append_managed_block(dst: Path, body: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    current = dst.read_text(encoding="utf-8") if dst.exists() else ""
    block = f"{MARKER_START}\n{body.strip()}\n{MARKER_END}"
    if MARKER_START in current and MARKER_END in current:
        before = current.split(MARKER_START, 1)[0].rstrip()
        after = current.split(MARKER_END, 1)[1].lstrip()
        merged = "\n\n".join(part for part in (before, block, after) if part)
    else:
        merged = "\n\n".join(part for part in (current.rstrip(), block) if part)
    dst.write_text(merged + "\n", encoding="utf-8")
    print(f"[OK] Added managed instruction block -> {dst}")


def install_claude(project: Path, force: bool) -> None:
    dest = project / ".claude" / "plugins" / "ai-living-npc-engine"
    if dest.exists() and any(dest.iterdir()) and not force:
        raise FileExistsError(f"Claude plugin destination exists: {dest}. Use --force to merge/overwrite.")
    dest.mkdir(parents=True, exist_ok=True)
    for name in (".claude-plugin", "commands", "skills"):
        copy_dir(ROOT / name, dest / name, force=True)
    print("[NEXT] Load it with: claude --plugin-dir ./.claude/plugins/ai-living-npc-engine")


def install_codex(project: Path, force: bool) -> None:
    copy_dir(ROOT / ".agents" / "skills" / "ai-living-npc-engine",
             project / ".agents" / "skills" / "ai-living-npc-engine", force)
    copy_file(ROOT / ".agents" / "README.md", project / ".agents" / "AI-LIVING-NPC-ENGINE-README.md", force)


def install_copilot(project: Path, force: bool) -> None:
    copy_dir(ROOT / ".github" / "skills" / "ai-living-npc-engine",
             project / ".github" / "skills" / "ai-living-npc-engine", force)
    copy_file(ROOT / ".github" / "instructions" / "ai-living-npc-engine.instructions.md",
              project / ".github" / "instructions" / "ai-living-npc-engine.instructions.md", force)
    append_managed_block(project / ".github" / "copilot-instructions.md",
                         (ROOT / ".github" / "copilot-instructions.md").read_text(encoding="utf-8"))


def install_openai_agents(project: Path, force: bool) -> None:
    dest = project / "docs" / "ai-living-npc-engine" / "openai-agents-sdk"
    copy_dir(ROOT / "openai" / "agents-sdk", dest, force)
    copy_dir(ROOT / "skills" / "ai-living-npc-engine" / "references",
             dest / "skill-resources" / "references", force)
    copy_dir(ROOT / "skills" / "ai-living-npc-engine" / "schemas",
             dest / "skill-resources" / "schemas", force)
    copy_dir(ROOT / "skills" / "ai-living-npc-engine" / "templates",
             dest / "skill-resources" / "templates", force)


def install_chatgpt(project: Path, force: bool) -> None:
    dest = project / "docs" / "ai-living-npc-engine" / "chatgpt-project"
    copy_dir(ROOT / "openai" / "chatgpt", dest, force)
    copy_dir(ROOT / "skills" / "ai-living-npc-engine" / "references",
             dest / "knowledge" / "references", force)
    copy_dir(ROOT / "skills" / "ai-living-npc-engine" / "schemas",
             dest / "knowledge" / "schemas", force)
    copy_dir(ROOT / "skills" / "ai-living-npc-engine" / "examples",
             dest / "knowledge" / "examples", force)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True,
                        choices=["claude", "codex", "copilot", "openai-agents", "chatgpt", "openai", "all"])
    parser.add_argument("--project", required=True, type=Path, help="Target game repository/project directory")
    parser.add_argument("--force", action="store_true", help="Allow merging or overwriting package-managed files")
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if not project.exists() or not project.is_dir():
        parser.error(f"Project directory does not exist: {project}")

    targets = {
        "claude": [install_claude],
        "codex": [install_codex],
        "copilot": [install_copilot],
        "openai-agents": [install_openai_agents],
        "chatgpt": [install_chatgpt],
        "openai": [install_codex, install_openai_agents, install_chatgpt],
        "all": [install_claude, install_codex, install_copilot, install_openai_agents, install_chatgpt],
    }
    for installer in targets[args.target]:
        installer(project, args.force)
    print(f"\nInstallation files prepared in: {project}")
    print("Note: verify loading in the actual agent/IDE version. OpenAI Agents SDK and ChatGPT Projects use instruction/resource bundles, not a universal plugin installer.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
