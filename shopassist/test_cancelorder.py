import asyncio

from agents import Agent, Runner

from shopassist.router import groq_model
from shopassist.tools import cancel_order, lookup_order


async def run_cancel_test() -> str:
    agent = Agent(
        name="OrdersAgentTest",
        instructions=(
            "You are an order specialist. "
            "Extract the order ID. "
            "Call lookup_order once, then cancel_order once only if the lookup succeeds. "
            "Return the tool result concisely."
        ),
        tools=[lookup_order, cancel_order],
        model=groq_model,
    )
    result = await Runner.run(
        agent,
        "Please cancel order A345-678.",
    )
    return str(result.final_output)


async def main() -> None:
    print("Cancel order result:", await run_cancel_test())


if __name__ == "__main__":
    asyncio.run(main())
