import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main(prompt, is_verbose):
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]
    if is_verbose:
        print(f"User prompt: {prompt}")
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages
    )
    print(response.text)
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
