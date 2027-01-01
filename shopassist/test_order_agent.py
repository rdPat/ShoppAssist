import asyncio

from agents import Agent, Runner

from shopassist.router import groq_model
from shopassist.tools import lookup_order


async def run_lookup_test() -> str:
    agent = Agent(
        name="OrdersAgentTest",
        instructions=(
            "You are an order lookup specialist. "
            "Extract the valid order ID. "
            "Call lookup_order once and summarize only the returned order information."
        ),
        tools=[lookup_order],
        model=groq_model,
    )
    result = await Runner.run(
        agent,
        "What is the status of order A123-456?",
    )
    return str(result.final_output)


async def main() -> None:
    print("Order lookup result:", await run_lookup_test())


if __name__ == "__main__":
    asyncio.run(main())
