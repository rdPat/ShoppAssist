import asyncio

from agents import Agent, Runner

from shopassist.router import groq_model
from shopassist.tools import raise_complaint


async def run_complaint_test() -> str:
    agent = Agent(
        name="ComplaintsAgentTest",
        instructions=(
            "You are a complaint specialist. "
            "Collect the issue and order ID if provided. "
            "Call raise_complaint once and do not promise a refund or resolution time."
        ),
        tools=[raise_complaint],
        model=groq_model,
    )
    result = await Runner.run(
        agent,
        "Order A123-456 arrived damaged. Please raise a complaint.",
    )
    return str(result.final_output)


async def main() -> None:
    print("Complaint result:", await run_complaint_test())


if __name__ == "__main__":
    asyncio.run(main())
