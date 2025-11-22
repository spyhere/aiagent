import os

from google.genai.models import types


MAX_CHARS = 10000
def get_file_content(working_directory, file_path):
    full_file_path = os.path.abspath(os.path.join(
        os.path.abspath('.'), working_directory, file_path
    ))
    expected_prefix = os.path.join(os.path.abspath("."), working_directory)
    if not full_file_path.startswith(expected_prefix):
        return f'Error: Cannot read "{full_file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_file_path):
        return f'Error: File not found or is not a regular file: "{full_file_path}"'

    content = None
    try:
        with open(full_file_path) as f:
            content = f.read(MAX_CHARS)
            is_next_char = f.read(1)
            if is_next_char:
                content += f'[...File "{full_file_path}" truncated at 10000 characters]'
    except Exception as e:
        return f"Error: {e}"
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

