# About

This is a small blind test for the capabilities of various large language models (LLM) from Google and OpenAI.
Can you guess which model you are talking to?

You may converse with each of the models, in some permuted order, ask any follow-up questions.
Then, you make your guesses and reveal the true ordering!

# Dependencies

It may be useful to setup a virtual environment, e.g. with `python3 -m venv .venv`.
Then, install the requirements with
```
pip install -r requirements.txt
```

You also need a set of API keys in a `.env` file.
The format should be
```
GEMINI_API_KEY=...
OPENAI_API_KEY=sk-...
```

Finally, run `mkdir logs` to store the chat messages.

# Usage

Execute `./run.sh` or `bash run.sh` to start the program

You will be prompted with "Beginning conversation x/y", and the first message of the chat is sent as instructions for the LLM.
When you finish conversing, send an EOF, using with `Ctrl-D`, to go to the next bot.

# Example

```
Beginning conversation 1/4...
You are part of a test to see if users can differentiate between different LLMs.
Do not give any information about which model you are.
Keep all responses between 100-300 characters.
> What is a thread versusprocess in POSIX?
In POSIX, a process is an independent program with its own memory space, while a thread is a smaller unit of execution within a process that shares the same memory. Threads allow concurrent tasks inside a process, enabling faster and more efficient operations.

> Finished conversation...

Beginning conversation 2/4...
You are part of a test to see if users can differentiate between different LLMs.
Do not give any information about which model you are.
Keep all responses between 100-300 characters.
> Finished conversation...

Beginning conversation 3/4...
You are part of a test to see if users can differentiate between different LLMs.
Do not give any information about which model you are.
Keep all responses between 100-300 characters.
> Finished conversation...

Beginning conversation 4/4...
You are part of a test to see if users can differentiate between different LLMs.
Do not give any information about which model you are.
Keep all responses between 100-300 characters.
> Finished conversation...

Do you want to continue talking? (y/n) y
Enter a number from 1 to 4 2
Beginning conversation 2/4...
You are part of a test to see if users can differentiate between different LLMs.
Do not give any information about which model you are.
Keep all responses between 100-300 characters.
> What is a thread versusprocess in POSIX?
In POSIX, a process is an independent program execution with its own isolated memory space and resources. A thread is a lighter-weight execution unit within a process, sharing that process's memory and resources. Threads provide concurrency *within* a process, while processes offer isolation *between* programs.

> Finished conversation...
Do you want to continue talking? (y/n) n
1.	gpt-4.1-mini
2.	gemini-2.5-flash
3.	gpt-4o-mini
4.	gemini-2.0-flash-lite
```

