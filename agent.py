import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.reasoning import ReasoningTools
from tools import get_tools, get_query_tools
from prompts import get_ingest_prompt, get_query_prompt, get_compile_prompt

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "google/gemma-4-26b-a4b-it"


def get_llm():
    return OpenAIChat(
        id=MODEL,
        api_key=OPENROUTER_API_KEY,
        base_url=OPENROUTER_BASE_URL,
    )


def run_ingest(filename: str):
    agent = Agent(
        model=get_llm(),
        tools=get_tools(),
        instructions=get_ingest_prompt(filename),
        markdown=True,
        debug_mode=True,
        add_datetime_to_context=True
    )

    print(f"\n>>> Starting ingest: {filename}\n")
    print("=" * 60)

    agent.run(
        f"Ingest this file from raw/: {filename}",
       
    )

    print("=" * 60)
    print(">>> Ingest complete.")


def run_query(question: str):
    agent = Agent(
        model=get_llm(),
        tools=get_query_tools() + [ReasoningTools(add_instructions=True)],
        instructions=get_query_prompt(),
        markdown=True,
        debug_mode=True,
        add_datetime_to_context=True,
    )

    print(f"\n>>> Query: {question}\n")
    print("=" * 60)

    response = agent.run(question)

    print("=" * 60)

    # Compound: evaluate and file back good answers into the wiki
    if response and response.content:
        run_compile(question, response.content)


def run_compile(question: str, answer: str):
    """Evaluate a query answer and file it back into the wiki if it contains novel synthesis."""
    agent = Agent(
        model=get_llm(),
        tools=get_tools(),
        instructions=get_compile_prompt(question, answer),
        markdown=True,
        debug_mode=True,
        add_datetime_to_context=True,
    )

    print(f"\n>>> Evaluating answer for compounding...\n")
    print("-" * 60)

    agent.run("Evaluate the answer and file it back into the wiki if it contains novel synthesis.")

    print("-" * 60)
    print(">>> Compile step complete.")
