import os
from google.genai.models import types


def get_files_info(working_directory, directory=".") -> str:
    full_path = os.path.abspath(os.path.join(
        os.path.abspath('.'), working_directory, directory
    ))
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    expected_prefix = os.path.join(os.path.abspath("."), working_directory)
    if not full_path.startswith(expected_prefix):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    res = ""
    for it in os.listdir(full_path):
        path = os.path.join(full_path, it)
        res += f"- {it}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}\n"
    return res

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

