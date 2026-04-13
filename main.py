import os
import sys
import time
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError

parser = argparse.ArgumentParser(description="AI47")
parser.add_argument("user_prompt", type=str, help="enter prompt here")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)
for _ in range(20):
    #try:
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0)
        )
            
    #except (errors.ServerError, errors.ClientError):
     #   print("API error, waiting 30 seconds...")
      #  time.sleep(30)
       # continue
        
    for candidate in response.candidates:
        messages.append(candidate.content)

    function_responses = []
    for part in response.candidates[0].content.parts:
        if part.function_call:
            result = call_function(part.function_call)
            function_responses.extend(result.parts)
            
    if not function_responses:
        print(response.text)
        break
        
    messages.append(types.Content(role="user", parts=function_responses))
    
    import time
    time.sleep(13)
    
    if _ == 19:
        print("Agent 47 failed within 20 iterations")
        sys.exit(1)        
    
if response.usage_metadata == None:
    raise RuntimeError('metadata not found')

if args.verbose:
    print(f'User prompt: {args.user_prompt}')
    print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {response.usage_metadata.candidates_token_count}')

function_call_response = []    
if response.function_calls == None:
    print(response.text)
else:
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, verbose=args.verbose)
        if not function_call_result.parts:
            raise Exception("error encountered")
        if function_call_result.parts[0].function_response == None:
            raise Exception("error encountered")
        if function_call_result.parts[0].function_response.response == None:
            raise Exception("error encountered")
        function_call_response.append(function_call_result.parts[0])
        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
            
        
        #print(f"Calling function: {function_call.name}({function_call.args})")

def main():
    print("Agent-ai47")


if __name__ == "__main__":
    main()
