import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from utils.ask_ai import ask_ai
from utils.error_messages import ErrorMessage


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ]
)

def main(prompt: str, is_verbose = False):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    messages: list[types.Content] = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    called_functions: list[types.Part] = []
    if is_verbose:
        print(f"User prompt: {prompt}")
    try:
        for _ in range(0,20):
            res = ask_ai(client, available_functions, messages, called_functions, is_verbose)
            if res:
                break
    except Exception as e:
        print(ErrorMessage.GENERIC(e))
        sys.exit(1)

if len(sys.argv) < 2:
    print(ErrorMessage.MAIN_NO_SECOND_ARG)
    sys.exit(1)


if __name__ == "__main__":
    if not sys.argv[1]:
        print("Provide the prompt.")
        sys.exit(1)
    is_verbose = "--verbose" in sys.argv
    main(sys.argv[1], is_verbose)
