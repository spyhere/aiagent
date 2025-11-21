import os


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

