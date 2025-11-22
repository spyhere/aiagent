import os
import subprocess

from google.genai.models import types


def run_python_file(working_directory: str, file_path: str, args=[]):
    if  ("." not in file_path) or not file_path.split(".")[-1].endswith("py"):
        return f'Error: "{file_path}" is not a Python file.'
    full_path = os.path.abspath(os.path.join(
        os.path.abspath('.'), working_directory, file_path
    ))
    expected_prefix = os.path.join(os.path.abspath("."), working_directory)
    if not full_path.startswith(expected_prefix):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'

    completed_process = None
    try:
        completed_process = subprocess.run(
            ["python3", full_path] + args,
            timeout=30,
            capture_output=True,
            text=True
        )
    except Exception as e:
        return f"Error: executing Python file: {e}"

    if completed_process.returncode != 0:
        return f"Process exited with code {completed_process.returncode}"
    if not completed_process.stdout and not completed_process.stderr:
        return "No output produced."

    return f"STDOUT: {completed_process.stdout}" if completed_process.stdout else f"STDERR: {completed_process.stderr}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file with or without arguments. File is relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the required file assuming working directory as the root."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="The array of strings that are treated as arguments for the given file to be run."
                )
            )
        }
    )
)

