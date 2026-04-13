import sys
import os
from langchain_groq import ChatGroq
from langchain.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

# --- Config ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "llama-3.3-70b-versatile"

# --- Load LLM ---
llm = ChatGroq(
    model=MODEL,
    api_key=GROQ_API_KEY,
    temperature=0.3,
)

def read_file(path: str) -> str:
    """Read a text file and return its contents."""
    if not os.path.exists(path):
        print(f"Error: File '{path}' not found.")
        sys.exit(1)

    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def summarize(content: str) -> str:
    """Ask the LLM to summarize the file content."""
    messages = [
        SystemMessage(content="You are a helpful assistant that summarizes documents clearly and concisely."),
        HumanMessage(content=f"Please summarize the following document:\n\n{content}")
    ]
    response = llm.invoke(messages)
    return response.content

def ask_question(content: str, question: str) -> str:
    """Ask a question about the file content."""
    messages = [
        SystemMessage(content="You are a helpful assistant. Answer questions based only on the document provided."),
        HumanMessage(content=f"Document:\n\n{content}\n\nQuestion: {question}")
    ]
    response = llm.invoke(messages)
    return response.content

def main():
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <file_path>")
        sys.exit(1)

    file_path = sys.argv[1]
    print(f"\nReading: {file_path}")

    content = read_file(file_path)
    print(f"File loaded ({len(content)} characters)\n")

    # Auto summarize on load
    print("=" * 50)
    print("SUMMARY")
    print("=" * 50)
    summary = summarize(content)
    print(summary)
    print()

    # Q&A loop
    print("=" * 50)
    print("Ask questions about the file (type 'exit' to quit)")
    print("=" * 50)

    while True:
        question = input("\nYou: ").strip()
        if question.lower() in ("exit", "quit", "q"):
            print("Bye!")
            break
        if not question:
            continue

        answer = ask_question(content, question)
        print(f"\nAgent: {answer}")

if __name__ == "__main__":
    main()