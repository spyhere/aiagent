import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.call_function import call_function
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file
    ]
)

messages = []
called_functions = []
def main(prompt, is_verbose):
    messages.append(types.Content(role="user", parts=[types.Part(text=prompt)]))
    if is_verbose:
        print(f"User prompt: {prompt}")
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
    )
    print(response.text)
    if response.function_calls:
        for func_call in response.function_calls:
            func_call.args
            res = call_function(func_call, is_verbose)
            if (not res.parts) or (not res.parts[0].function_response) or (not res.parts[0].function_response.response):
                raise Exception('Error: expecting to have "response" property in the result of the function call.')
            called_functions.append(res.parts[0])

    if is_verbose and response.usage_metadata:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if len(sys.argv) < 2:
    print("usage: Pass a second argument as a string for prompting")
    sys.exit(1)


if __name__ == "__main__":
    is_verbose = False
    if len(sys.argv) == 3:
        if sys.argv[2] == "--verbose":
            is_verbose = True
        else:
            print(f"unkown argument: {sys.argv[2]}")
            sys.exit(1)
    main(sys.argv[1], is_verbose)
