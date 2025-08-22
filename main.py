import random

from dotenv import load_dotenv
from google import genai
from openai import OpenAI

instructions = (
    "You are part of a test to see if users can differentiate between different LLMs.\n"
    "Do not give any information about which model you are.\n"
    "Keep all responses between 100-300 characters."
)


class OpenAIChat:
    def __init__(self, model="gpt-4o-mini"):
        self.client = OpenAI()
        self.model = model
        self.messages = []

    def send_message(self, msg: str):
        # Add user message
        self.messages.append({"role": "user", "content": msg})

        # Stream response
        response = self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=self.messages,
        )
        reply = response.output_text
        self.messages.append({"role": "assistant", "content": reply})
        print(reply.strip())


class GeminiChat:
    # note for future: maybe it would be easier to just use the OpenAI library
    # https://ai.google.dev/gemini-api/docs/openai

    def __init__(self, model="gemini-2.5-flash"):
        self.client = genai.Client()
        self.model = model
        self.chat = self.client.chats.create(
            model=model,
            config=genai.types.GenerateContentConfig(system_instruction=instructions),
        )

    def send_message(self, msg):
        response = self.chat.send_message(msg)
        print(response.text.strip())


def do_chat(chat, i, n):
    print(f"Beginning conversation {i + 1}/{n}...")
    print(instructions)
    try:
        while True:
            msg = input("> ")
            chat.send_message(msg)
            print()
    except EOFError:
        pass
    print("Finished conversation...")


def query_continue():
    while True:
        more = input("Do you want to continue talking? (y/n) ").strip().lower()
        if more not in ["y", "n"]:
            print(f"Invalid response '{more}'")
            continue
        return more == "y"


def query_model(n):
    while True:
        model = input(f"Enter a number from 1 to {n} ").strip().lower()
        if not model.isdigit() or int(model) < 1 or int(model) > n:
            print(f"Invalid response '{model}'")
            continue
        return int(model) - 1


def main():
    load_dotenv()

    chats = [
        OpenAIChat("gpt-4o-mini"),
        OpenAIChat("gpt-4.1-mini"),
        GeminiChat("gemini-2.5-flash"),
        GeminiChat("gemini-2.0-flash-lite"),
    ]
    random.shuffle(chats)

    for i, chat in enumerate(chats):
        do_chat(chat, i, len(chats))
        print()

    while query_continue():
        model = query_model(len(chats))
        do_chat(chats[model], model, len(chats))

    for i, chat in enumerate(chats):
        print(f"{i + 1}.\t{chat.model}")


if __name__ == "__main__":
    main()
