import os
import sys
import subprocess
import tempfile
import shutil
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, Any, Optional, List
from enum import Enum


class ScriptType(Enum):
    """Supported script types."""
    PYTHON = "python"
    JAVASCRIPT = "javascript"
    JS = "js"


@dataclass
class SandboxConfig:
    """Configuration for the sandbox execution environment."""
    timeout: int = 30
    memory_limit_mb: int = 512
    cpu_limit: float = 1.0
    allow_network: bool = False
    allowed_modules: List[str] = None
    working_dir: Optional[Path] = None
    script_type: ScriptType = ScriptType.PYTHON

    def __post_init__(self):
        if self.allowed_modules is None:
            self.allowed_modules = [
                "math", "json", "datetime", "random", "string",
                "collections", "itertools", "functools", "re",
                "typing", "dataclasses", "enum", "uuid"
            ]


class SandboxResult:
    """Result from a sandbox execution."""
    def __init__(self):
        self.success: bool = False
        self.stdout: str = ""
        self.stderr: str = ""
        self.return_code: int = 0
        self.output: Any = None
        self.error: Optional[str] = None


def execute_script(
    script: str,
    config: Optional[SandboxConfig] = None,
    args: Optional[List[str]] = None
) -> SandboxResult:
    """
    Execute a script in a sandboxed environment.

    Args:
        script: The script to execute.
        config: Sandbox configuration options.
        args: Command line arguments to pass to the script.

    Returns:
        SandboxResult with execution details.
    """
    if config is None:
        config = SandboxConfig()

    result = SandboxResult()

    try:
        # Create a temporary directory for the script
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)

            # Determine script type and file extension
            script_type = config.script_type
            if script_type == ScriptType.JAVASCRIPT or script_type == ScriptType.JS:
                script_file = temp_path / "skill_script.js"
                wrapped_script = _wrap_javascript(script, config)
            else:
                script_file = temp_path / "skill_script.py"
                wrapped_script = _wrap_python(script, config)

            # Write the script to a file
            with open(script_file, "w", encoding="utf-8") as f:
                f.write(wrapped_script)

            # Prepare the working directory
            working_dir = config.working_dir or temp_path

            # Build the command
            cmd = _get_command(script_type, script_file, args)
            if not cmd:
                result.error = f"Unsupported script type: {script_type}"
                result.return_code = -3
                return result

            # Set up environment
            env = os.environ.copy()
            env["PYTHONPATH"] = str(temp_path)
            env["NODE_PATH"] = str(temp_path)
            if not config.allow_network:
                env["http_proxy"] = ""
                env["https_proxy"] = ""
                env["HTTP_PROXY"] = ""
                env["HTTPS_PROXY"] = ""

            # Execute the script
            proc = subprocess.Popen(
                cmd,
                cwd=str(working_dir),
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            try:
                stdout, stderr = proc.communicate(timeout=config.timeout)
                result.stdout = stdout
                result.stderr = stderr
                result.return_code = proc.returncode
                result.success = proc.returncode == 0

                if result.success:
                    # Try to parse the output file if it exists
                    output_file = temp_path / "output.json"
                    if output_file.exists():
                        import json
                        with open(output_file, "r", encoding="utf-8") as f:
                            result.output = json.load(f)
                else:
                    result.error = stderr

            except subprocess.TimeoutExpired:
                proc.kill()
                result.error = f"Script execution timed out after {config.timeout} seconds"
                result.return_code = -1

    except Exception as e:
        result.error = str(e)
        result.return_code = -2

    return result


def _get_command(script_type: ScriptType, script_file: Path, args: Optional[List[str]]) -> Optional[List[str]]:
    """Get the command to execute the script."""
    if script_type == ScriptType.PYTHON:
        cmd = [sys.executable, str(script_file)]
    elif script_type == ScriptType.JAVASCRIPT or script_type == ScriptType.JS:
        # Try to find node or nodejs
        node_cmd = shutil.which("node") or shutil.which("nodejs")
        if not node_cmd:
            return None
        cmd = [node_cmd, str(script_file)]
    else:
        return None

    if args:
        cmd.extend(args)
    return cmd


def _wrap_python(script: str, config: SandboxConfig) -> str:
    """Wrap the Python script with simple parameter handling."""
    wrapper = f'''
import sys
import json
from pathlib import Path

# User script
# ====================

{script}

# ====================
# Capture output

try:
    output_file = Path(sys.argv[0]).parent / "output.json"
    if 'run' in globals() and callable(run):
        # Check if _params is available and pass it
        if '_params' in globals():
            result = run(**_params)
        else:
            result = run()
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False)
    elif 'main' in globals() and callable(main):
        result = main()
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False)
except Exception as e:
    print(f"Error executing: {{e}}", file=sys.stderr)
    sys.exit(1)
'''
    return wrapper


def _wrap_javascript(script: str, config: SandboxConfig) -> str:
    """Wrap the JavaScript script with simple parameter handling."""
    wrapper = f'''
const fs = require('fs');
const path = require('path');

// User script
// ====================

{script}

// ====================
// Capture output

(async function() {{
    try {{
        const outputFile = path.join(path.dirname(process.argv[1]), 'output.json');
        let result;

        if (typeof run === 'function') {{
            const params = typeof _params !== 'undefined' ? _params : {{}};
            result = typeof run.constructor === 'function' && run.constructor.name === 'AsyncFunction'
                ? await run(params)
                : run(params);
        }} else if (typeof main === 'function') {{
            result = typeof main.constructor === 'function' && main.constructor.name === 'AsyncFunction'
                ? await main()
                : main();
        }}

        if (result !== undefined) {{
            fs.writeFileSync(outputFile, JSON.stringify(result), 'utf-8');
        }}
    }} catch (e) {{
        console.error('Error executing:', e);
        process.exit(1);
    }}
}})();
'''
    return wrapper
