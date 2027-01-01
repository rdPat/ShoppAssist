import asyncio

from agents import Agent, Runner

from shopassist.router import groq_model
from shopassist.tools import FAQ_retrieval


async def run_knowledge_test() -> str:
    agent = Agent(
        name="KnowledgeAgentTest",
        instructions=(
            "Call FAQ_retrieval once with the complete customer question. "
            "Answer only from the retrieval result."
        ),
        tools=[FAQ_retrieval],
        model=groq_model,
    )
    result = await Runner.run(
        agent,
        "How long does standard shipping take?",
    )
    return str(result.final_output)


async def main() -> None:
    print("Knowledge result:", await run_knowledge_test())


if __name__ == "__main__":
    asyncio.run(main())
