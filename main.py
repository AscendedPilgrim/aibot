import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
import sys
from prompts import system_prompt
from functions.call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError('Cannot find API key')

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        print('Calling Gemini...', file=sys.stderr, flush=True)
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt, 
                temperature=0,
                ),
        )

        for candidate in response.candidates:
            messages.append(candidate.content)

        print('Gemini returned...', file=sys.stderr, flush=True)
        
        if not response.usage_metadata:
            raise RuntimeError('No meta data')

        if args.verbose:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
        if response.function_calls:
            results_list = []
            for each in response.function_calls:
                result = call_function(each, args.verbose)
                if result.parts:
                    if result.parts[0].function_response:
                        if result.parts[0].function_response.response is None:
                            raise Exception('Response.response is None')
                        else:
                            results_list.append(result.parts[0])
                    else:
                        raise Exception('Response is None')
                else:
                    raise Exception('Function call has no parts')
                if args.verbose:
                    print(f'-> {result.parts[0].function_response.response}')
            messages.append(types.Content(role='user', parts=results_list))
        else:
            print(response.text) 
            return
    

    sys.exit(1)

if __name__ == "__main__":
    main()
