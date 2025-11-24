import os
import subprocess
from google.genai.models import types
from functions.helpers import get_validated_path
from utils.error_messages import ErrorMessage


def run_python_file(working_directory: str, file_path: str, args: list[str]=[]) -> str:
    if  ("." not in file_path) or not file_path.split(".")[-1].endswith("py"):
        return ErrorMessage.NOT_A_PYTHON_FILE(file_path)
    full_path, is_outside_root = get_validated_path(working_directory, file_path)
    if is_outside_root:
        return ErrorMessage.EXECUTE_OUTSIDE_WD(file_path)
    if not os.path.exists(full_path):
        return ErrorMessage.FILE_NOT_FOUND(file_path)

    completed_process = None
    try:
        completed_process = subprocess.run(
            ["python3", full_path] + args,
            timeout=30,
            capture_output=True,
            text=True
        )
    except Exception as e:
        return ErrorMessage.ERROR_WHILE_EXECUTING(e)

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
                    description="Optinal argument. This is array of strings that are treated as arguments for the given file to be run."
                )
            )
        }
    )
)

