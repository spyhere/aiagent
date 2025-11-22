from functools import reduce
from google import genai
from google.genai import types
from constants import AI_MODEL, SYSTEM_PROMPT
from functions.call_function import call_function
from utils.error_messages import ErrorMessage


def get_f_result_from_part(part: types.Part) -> str:
    if part.function_response and part.function_response.response:
        return part.function_response.response["result"]
    return ""

def ask_ai(client: genai.Client, available_functions: types.Tool, messages: list[types.Content], called_functions: list[types.Part], is_verbose: bool):
    response = client.models.generate_content(
        model=AI_MODEL,
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, tools=[available_functions])
    )
    if response.candidates and response.candidates[0] and response.candidates[0].content:
        messages.append(response.candidates[0].content)
    if response.function_calls:
        for func_call in response.function_calls:
            res = call_function(func_call, is_verbose)
            if (not res.parts) or (not res.parts[0].function_response) or (not res.parts[0].function_response.response):
                raise Exception(ErrorMessage.MAIN_NO_RESPONSE)
            called_functions.append(res.parts[0])
    elif response.text:
        print(response.text)
        return response.text

    messages.append(types.Content(
        role="user",
        parts=[types.Part(text=reduce(lambda acc, n: acc + get_f_result_from_part(n) + "\n", called_functions, ""))]
    ))
    if is_verbose and response.usage_metadata:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

