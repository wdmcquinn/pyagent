import os
import argparse
import json
from openai import OpenAI
from dotenv import load_dotenv
from prompts import system_prompt
from call_functions import *

def generate_content(client: OpenAI, messages: list, verbose: bool):
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free", # openrouter/free
            messages=messages,
            temperature=0,
            tools=available_functions,
            )
    
        if not response.usage:
            raise RuntimeError("Failed API request")

        if verbose:
            print(f"User prompt: {get_last_user_message(messages)}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose)
                if not result_message["content"]:
                    raise ValueError("The result was invalid!")
                if verbose:
                    print (f"->{result_message['content']}")
                messages.append(result_message)
        else:
            print(message.content)
            return
    print("The max number of calls has been reached.")
    exit(code=1)

def get_last_user_message(messages: list):
    for message in reversed(messages):
        if isinstance(message, dict):
            if message['role'] =="user":
                return message["content"]
        else:
            if message.role == "user":
                return message.content
    return None


def main():
    load_dotenv()
 
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise Exception("OPENROUTER_API_KEY not found!")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user","content":args.user_prompt},
        ]
    

    generate_content(client, messages, args.verbose)

if __name__ == "__main__":
    main()
