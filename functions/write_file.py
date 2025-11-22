import os

from google.genai.models import types


def write_file(working_directory, file_path, content):
    full_file_path = os.path.abspath(os.path.join(
        os.path.abspath('.'), working_directory, file_path
    ))
    expected_prefix = os.path.join(os.path.abspath("."), working_directory)
    if not full_file_path.startswith(expected_prefix):
        return f'Error: Cannot write to "{full_file_path}" as it is outside the permitted working directory'

    splitted_path = full_file_path.split("/")
    dir_path = "/".join(splitted_path[:-1]) + "/"
    try:
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
        with open(full_file_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"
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

