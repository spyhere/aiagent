import os
from google.genai.models import types
from constants import MAX_CHARS
from functions.helpers import get_validated_path
from utils.error_messages import ErrorMessage


def get_file_content(working_directory: str, file_path: str) -> str:
    full_file_path, is_outside_root = get_validated_path(working_directory, file_path)
    if is_outside_root:
        return ErrorMessage.READ_OUTSIDE_WD(full_file_path)
    if not os.path.isfile(full_file_path):
        return ErrorMessage.FILE_NOT_FOUND(full_file_path)

    content = None
    try:
        with open(full_file_path) as f:
            content = f.read(MAX_CHARS)
            is_next_char = f.read(1)
            if is_next_char:
                content += f'[...File "{full_file_path}" truncated at 10000 characters]'
    except Exception as e:
        return ErrorMessage.GENERIC(e)
    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the content of a specified file, constrained to the working directory. Capped to 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the required file assuming working directory as the root."
            )
        }
    )
)

