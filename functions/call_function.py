from google.genai.models import types
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file
from utils.error_messages import ErrorMessage


functions_dict = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file
}
working_directory = "./calculator"

def call_function(function_call_part: types.FunctionCall, verbose=False) -> types.Content:
    assert function_call_part.name
    function_name = function_call_part.name
    args = function_call_part.args if function_call_part.args else {}
    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name not in functions_dict:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": ErrorMessage.UNKNOWN_FUNC(function_name)},
                )
            ],
        )

    function_result = functions_dict[function_name](working_directory, **args)
    if verbose:
        print(f"-> {function_result}")
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )


