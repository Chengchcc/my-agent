import os
import re
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from langchain.tools import tool


SKILLS_DIR = Path(__file__).parent.parent.parent.parent / "skills"


def _parse_skill_md(skill_md_path: Path) -> Optional[Dict[str, Any]]:
    """
    Parse a SKILL.md file with YAML frontmatter.

    Format:
    ---
    name: skill-name
    description: Skill description
    ---

    # Skill Title
    ... content ...
    """
    if not skill_md_path.exists():
        return None

    try:
        with open(skill_md_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Parse YAML frontmatter
        frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
        if not frontmatter_match:
            return None

        frontmatter_str = frontmatter_match.group(1)
        frontmatter = {}

        # Simple YAML parser for name and description
        for line in frontmatter_str.split('\n'):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if ':' in line:
                key, value = line.split(':', 1)
                frontmatter[key.strip()] = value.strip()

        name = frontmatter.get('name')
        if not name:
            return None

        return {
            "name": name,
            "description": frontmatter.get('description', ''),
            "version": frontmatter.get('version', '1.0.0'),
            "author": frontmatter.get('author', ''),
            "_path": str(skill_md_path),
            "_content": content
        }
    except Exception as e:
        return {"error": f"Failed to parse {skill_md_path}: {str(e)}"}


def _find_script_file(skill_dir: Path, skill_name: str) -> Optional[Path]:
    """Find the script file (either .py or .js)."""
    # Try with hyphens first
    py_script = skill_dir / f"{skill_name}.py"
    if py_script.exists():
        return py_script

    js_script = skill_dir / f"{skill_name}.js"
    if js_script.exists():
        return js_script

    mjs_script = skill_dir / f"{skill_name}.mjs"
    if mjs_script.exists():
        return mjs_script

    # Try with underscores
    underscore_name = skill_name.replace('-', '_')
    py_script = skill_dir / f"{underscore_name}.py"
    if py_script.exists():
        return py_script

    js_script = skill_dir / f"{underscore_name}.js"
    if js_script.exists():
        return js_script

    # Just look for any .py or .js file in the directory
    py_files = list(skill_dir.glob("*.py"))
    if py_files:
        return py_files[0]

    js_files = list(skill_dir.glob("*.js"))
    if js_files:
        return js_files[0]

    return None


def _detect_script_language(script_path: Optional[Path]) -> str:
    """Detect the script language from the file extension."""
    if not script_path:
        return "unknown"
    suffix = script_path.suffix.lower()
    if suffix == ".py":
        return "python"
    elif suffix in (".js", ".mjs"):
        return "javascript"
    return "unknown"


def _get_all_skills() -> List[Dict[str, Any]]:
    """Get all available skills from the skills directory."""
    skills = []
    if not SKILLS_DIR.exists():
        return skills

    # First, check for subdirectories (anthropics/skills style)
    for item in SKILLS_DIR.iterdir():
        if item.is_dir():
            skill_md = item / "SKILL.md"
            if skill_md.exists():
                skill = _parse_skill_md(skill_md)
                if skill and "error" not in skill:
                    # Find script file
                    script_path = _find_script_file(item, skill["name"])
                    skill["_script_path"] = str(script_path) if script_path else None
                    skill["language"] = _detect_script_language(script_path)
                    skills.append(skill)

    # Also check for legacy JSON files in root for backward compatibility
    for json_file in SKILLS_DIR.glob("*.json"):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                skill = json.load(f)
            skill["_path"] = str(json_file)
            skill["_legacy"] = True
            skill["language"] = skill.get("language", "python")
            skills.append(skill)
        except Exception:
            pass

    return skills


@tool("list_skills", parse_docstring=True)
def list_skills() -> str:
    """List all available skills.

    Returns:
        A formatted string with all available skills and their descriptions.
    """
    skills = _get_all_skills()

    if not skills:
        skills_dir_str = str(SKILLS_DIR.absolute())
        return f"No skills found in {skills_dir_str}. Create a subdirectory with SKILL.md file."

    result = ["Available Skills:\n"]
    for skill in skills:
        name = skill.get("name", "Unnamed Skill")
        description = skill.get("description", "No description")
        version = skill.get("version", "1.0.0")
        language = skill.get("language", "unknown")
        legacy = " (legacy)" if skill.get("_legacy") else ""
        result.append(f"- {name} (v{version}) [{language}]{legacy}: {description}")

    return "\n".join(result)


@tool("load_skill", parse_docstring=True)
def load_skill(skill_name: str) -> str:
    """Load a specific skill by name.

    Args:
        skill_name: The name of the skill to load.

    Returns:
        The skill configuration as a JSON string.
    """
    skills = _get_all_skills()

    for skill in skills:
        if skill.get("name") == skill_name:
            # Remove internal fields before returning
            skill_copy = skill.copy()
            skill_copy.pop("_path", None)
            skill_copy.pop("_content", None)
            skill_copy.pop("_script_path", None)
            skill_copy.pop("_legacy", None)
            return json.dumps(skill_copy, indent=2, ensure_ascii=False)

    return f"Skill '{skill_name}' not found. Use list_skills to see available skills."


@tool("get_skill_script", parse_docstring=True)
def get_skill_script(skill_name: str) -> str:
    """Get the executable script for a skill.

    Args:
        skill_name: The name of the skill.

    Returns:
        The script content if available.
    """
    skills = _get_all_skills()

    for skill in skills:
        if skill.get("name") == skill_name:
            # For new style (directory with SKILL.md)
            if "_script_path" in skill and skill["_script_path"]:
                script_path = Path(skill["_script_path"])
                if script_path.exists():
                    with open(script_path, "r", encoding="utf-8") as f:
                        return f"// Script: {script_path.name}\n\n{f.read()}"
            # For legacy JSON style
            elif "_path" in skill:
                skill_path = Path(skill["_path"])
                script_path = _find_script_file(skill_path.parent, skill_name)
                if script_path:
                    with open(script_path, "r", encoding="utf-8") as f:
                        return f"// Script: {script_path.name}\n\n{f.read()}"

            return f"No script found for skill '{skill_name}'."

    return f"Skill '{skill_name}' not found."
