import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args=None):
    if args is None:
        args = []

    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"  # Force Python subprocess to use UTF-8 encoding

        result = subprocess.run(
            [sys.executable, file_path] + args,
            cwd=abs_working_dir,
            timeout=30,
            capture_output=True,
            env=env
        )

        stdout = result.stdout.decode("utf-8", errors="replace")
        stderr = result.stderr.decode("utf-8", errors="replace")

        parts = []
        if stdout:
            parts.append("STDOUT: " + stdout.strip())
        if stderr:
            parts.append("STDERR: " + stderr.strip())
        if not parts:
            parts.append("No output produced.")
        if result.returncode != 0:
            parts.append(f"Process exited with code {result.returncode}")

        return "\n".join(parts)
        

    except Exception as e:
        return f"Error: executing Python file: {e}"
    


schema_run_python_file = types.FunctionDeclaration( name="run_python_file",
                                                    description="Runs a python file with the python3 enterpreter. Accepts additional CLI args as an optional array",
                                                      parameters=types.Schema( type=types.Type.OBJECT,
                                                                               properties={ "file_path": types.Schema( type=types.Type.STRING,
                                                                                                                       description="The file to run, relative to the working directory.", ),
                                                                                                                         "args": types.Schema( type=types.Type.ARRAY, description="An optional array of strings to be used as the CLI args for the Python file", items=types.Schema(type=types.Type.STRING) ) }, ), )
