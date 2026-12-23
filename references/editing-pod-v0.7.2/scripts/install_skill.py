#!/usr/bin/env python3
"""Remove legacy pod-*/editing-pod skills and install the Editing POD v0.7.2 skill across workspace harnesses.

Usage:
    python editing-pod-v0.7.2/scripts/install_skill.py
"""
import os
import re
import shutil
import subprocess
from pathlib import Path


def is_reparse_point(path: Path) -> bool:
    """Return True if path is a symlink or Windows directory junction."""
    if path.is_symlink():
        return True
    is_junction = getattr(path, "is_junction", None)
    if callable(is_junction):
        return is_junction()
    return False


def remove_entry(path: Path) -> None:
    """Remove an existing junction, symlink, or directory."""
    if is_reparse_point(path):
        if os.name == "nt":
            subprocess.run(
                ["cmd", "/c", "rmdir", str(path)],
                check=True,
                capture_output=True,
                text=True,
            )
        else:
            path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


def create_junction(link_path: Path, target_path: Path) -> None:
    """Create a directory junction (Windows) or symlink (POSIX)."""
    link_path.parent.mkdir(parents=True, exist_ok=True)
    if link_path.exists() or is_reparse_point(link_path):
        remove_entry(link_path)
    if os.name == "nt":
        subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link_path), str(target_path)],
            check=True,
            capture_output=True,
            text=True,
        )
    else:
        link_path.symlink_to(target_path, target_is_directory=True)


def validate_skill_md(skill_md: Path) -> str:
    """Validate YAML frontmatter has name and description; return skill name."""
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
    if not m:
        raise ValueError(f"Missing YAML frontmatter in {skill_md}")
    fm = m.group(1)
    name_m = re.search(r"^name:\s*(.+)$", fm, flags=re.M)
    desc_m = re.search(r"^description:\s*(.+)$", fm, flags=re.M)
    if not name_m or not desc_m:
        raise ValueError(f"Frontmatter missing name or description in {skill_md}")
    return name_m.group(1).strip().strip('"').strip("'")


def main() -> int:
    pack_root = Path(__file__).resolve().parent.parent
    repo_root = pack_root.parent
    skill_src = pack_root / "skills" / "editing-pod"
    validate_skill_md(skill_src / "SKILL.md")

    harness_dirs = [
        repo_root / ".agent" / "skills",
        repo_root / ".agents" / "skills",
        repo_root / ".claude" / "skills",
        repo_root / ".cursor" / "skills",
        repo_root / ".gemini" / "skills",
        repo_root / ".opencode" / "skills",
    ]

    removed_total = 0
    for hdir in harness_dirs:
        if not hdir.is_dir():
            continue
        for entry in list(hdir.iterdir()):
            if entry.name.startswith("pod-") or entry.name == "editing-pod":
                remove_entry(entry)
                removed_total += 1
    print(f"Removed {removed_total} previous pod-*/editing-pod entries across harnesses.")

    agent_skills = repo_root / ".agent" / "skills"
    agents_skills = repo_root / ".agents" / "skills"
    extra_targets = [
        p
        for p in (
            repo_root / ".claude" / "skills",
            repo_root / ".cursor" / "skills",
            repo_root / ".gemini" / "skills",
            repo_root / ".opencode" / "skills",
        )
        if p.parent.is_dir()
    ]

    agent_link = agent_skills / "editing-pod"
    create_junction(agent_link, skill_src)
    create_junction(agents_skills / "editing-pod", agent_link)
    for target_root in extra_targets:
        create_junction(target_root / "editing-pod", skill_src)

    print(f"Installed Editing POD v0.7.2 skill ('editing-pod') from '{pack_root.name}':")
    print("  .agent/skills/editing-pod -> editing-pod-v0.7.2/skills/editing-pod")
    print("  .agents/skills/editing-pod -> .agent/skills/editing-pod")
    for t in extra_targets:
        rel = str(t.relative_to(repo_root)).replace("\\", "/")
        print(f"  {rel}/editing-pod -> editing-pod-v0.7.2/skills/editing-pod")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
