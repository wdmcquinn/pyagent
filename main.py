import os
import argparse
from openai import OpenAI
from dotenv import load_dotenv

def generate_content(client: OpenAI, messages: list, verbose: bool):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
        )
    
    if not response.usage:
        raise RuntimeError("Failed API request")

    if verbose:
        print(f"User prompt: {get_last_user_message(messages)}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    print(response.choices[0].message.content)

def get_last_user_message(messages: list):
    for message in reversed(messages):
        if message['role'] =="user":
            return message["content"]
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
            {"role": "user","content":args.user_prompt,}
        ]
    
    generate_content(client, messages, args.verbose)

    
            
   
    


if __name__ == "__main__":
    main()
