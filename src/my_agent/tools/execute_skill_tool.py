import json
import re
from pathlib import Path
from typing import Optional, Tuple
from langchain.tools import tool
from my_agent.tools.skills_tool import _get_all_skills, SKILLS_DIR, _find_script_file as _find_script_from_skill
from my_agent.sandbox.sandbox import execute_script, SandboxConfig, ScriptType


def _find_script_file(skill_dir: Path, skill_name: str) -> Tuple[Optional[Path], Optional[ScriptType]]:
    """Find the script file and determine its type."""
    # Use the helper from skills_tool first
    script_path = _find_script_from_skill(skill_dir, skill_name)
    if script_path:
        suffix = script_path.suffix.lower()
        if suffix == ".py":
            return script_path, ScriptType.PYTHON
        elif suffix in (".js", ".mjs"):
            return script_path, ScriptType.JAVASCRIPT

    return None, None


def _inject_python_params(script_content: str, params_dict: dict) -> str:
    """Inject parameters into Python script."""
    params_line = f"_params = {json.dumps(params_dict)}\n"
    return params_line + script_content


def _inject_javascript_params(script_content: str, params_dict: dict) -> str:
    """Inject parameters into JavaScript script."""
    params_line = f"const _params = {json.dumps(params_dict)};\n"
    return params_line + script_content


@tool("execute_skill", parse_docstring=True)
def execute_skill_tool(skill_name: str, params: str = "{}") -> str:
    """Execute a skill's script in a sandboxed environment.

    Args:
        skill_name: The name of the skill to execute.
        params: JSON string of parameters to pass to the skill.

    Returns:
        The result from the skill execution.
    """
    # Find the skill
    skills = _get_all_skills()
    skill = None
    for s in skills:
        if s.get("name") == skill_name:
            skill = s
            break

    if not skill:
        return f"Skill '{skill_name}' not found."

    # Get the script path
    if "_script_path" in skill and skill["_script_path"]:
        # New style: we already have the script path from _get_all_skills
        script_path = Path(skill["_script_path"])
        language = skill.get("language", "python")
        if language == "python":
            script_type = ScriptType.PYTHON
        elif language in ("javascript", "js"):
            script_type = ScriptType.JAVASCRIPT
        else:
            script_type = None
    else:
        # Legacy style
        skill_path = Path(skill.get("_path", ""))
        script_path, script_type = _find_script_file(skill_path.parent, skill_name)

    if not script_path or not script_type:
        return f"No script found for skill '{skill_name}'. Looking for .py or .js file."

    # Read the script
    with open(script_path, "r", encoding="utf-8") as f:
        script_content = f.read()

    # Parse parameters
    try:
        params_dict = json.loads(params)
    except json.JSONDecodeError:
        params_dict = {}

    # Inject parameters into script
    if script_type == ScriptType.PYTHON:
        wrapped_script = _inject_python_params(script_content, params_dict)
    else:
        wrapped_script = _inject_javascript_params(script_content, params_dict)

    # Execute in sandbox
    config = SandboxConfig(
        timeout=30,
        allow_network=False,
        script_type=script_type
    )
    result = execute_script(wrapped_script, config)

    if result.success:
        output = {
            "success": True,
            "output": result.output,
            "stdout": result.stdout,
            "script_type": script_type.value
        }
        return json.dumps(output, indent=2, ensure_ascii=False)
    else:
        error_output = {
            "success": False,
            "error": result.error,
            "stderr": result.stderr,
            "stdout": result.stdout,
            "script_type": script_type.value
        }
        return json.dumps(error_output, indent=2, ensure_ascii=False)
