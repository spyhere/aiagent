

class ErrorMessage():
    ERROR_WHILE_EXECUTING = lambda s: f"Error: executing Python file: {s}"
    EXECUTE_OUTSIDE_WD = lambda s: f'Error: Cannot execute "{s}" as it is outside the permitted working directory'
    FILE_NOT_FOUND = lambda s: f'Error: File not found or is not a regular file: "{s}"'
    GENERIC = lambda s: f"Error: {s}"
    LIST_OUTSIDE_WD = lambda s: f'Error: Cannot list "{s}" as it is outside the permitted working directory'
    MAIN_NO_RESPONSE = 'Error: expecting to have "response" property in the result of the function call.'
    MAIN_NO_SECOND_ARG = "usage: Pass a second argument as a string for prompting"
    NOT_A_DIR = lambda s: f'Error: "{s}" is not a directory'
    NOT_A_PYTHON_FILE = lambda s: f'Error: "{s}" is not a Python file.'
    READ_OUTSIDE_WD = lambda s: f'Error: Cannot read "{s}" as it is outside the permitted working directory'
    UNKNOWN_FUNC = lambda s: f"Unknown function: {s}"
    WRITE_OUTSIDE_WD = lambda s: f'Error: Cannot write to "{s}" as it is outside the permitted working directory'

