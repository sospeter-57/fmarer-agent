# fmarer-agent

# File Summarizer Agent

A CLI AI agent that summarizes any text file and lets you ask questions about it.
Built with LangChain + Groq (Mixtral).

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set your Groq API key:
```bash
export GROQ_API_KEY=your_key_here
```
Get a free key at https://console.groq.com

## Usage

```bash
python summarizer.py path/to/your/file.txt
```

The agent will:
1. Load and read the file
2. Automatically generate a summary
3. Drop into a Q&A loop where you can ask anything about the file

## Example

```bash
python summarizer.py notes.txt

Reading: notes.txt
File loaded (2400 characters)

==================================================
SUMMARY
==================================================
The document covers...

==================================================
Ask questions about the file (type 'exit' to quit)
==================================================

You: What are the main points?
Agent: ...

You: exit
Bye!
```

## Supported files
Any plain text file — .txt, .md, .csv, .py, .go, etc.