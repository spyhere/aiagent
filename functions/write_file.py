import os
from google.genai.models import types
from functions.helpers import get_validated_path
from utils.error_messages import ErrorMessage


def write_file(working_directory: str, file_path: str, content: str) -> str:
    full_file_path, is_outside_root = get_validated_path(working_directory, file_path)
    if is_outside_root:
        return ErrorMessage.WRITE_OUTSIDE_WD(full_file_path)

    splitted_path = full_file_path.split("/")
    dir_path = "/".join(splitted_path[:-1]) + "/"
    try:
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
        with open(full_file_path, "w") as f:
            f.write(content)
    except Exception as e:
        return ErrorMessage.GENERIC(e)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the given content to the given file. If the path of the given file doesn't exist it will be created automatically.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the file assuming working directory as the root." +
                    "Can expect non existent path inside the working directory since given path will be recreated." +
                    "Expects a correct file name with extension at the end of the path." +
                    "If file doesn't exist yet it will be created with current call of this function."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The provided content that will be written in file by provided path." +
                    "If file existed and had a content it will be completely overwritten with this content."
            ),
        },
    ),
)

