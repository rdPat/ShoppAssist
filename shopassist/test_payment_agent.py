import asyncio

from agents import Agent, Runner

from shopassist.router import groq_model
from shopassist.tools import check_payment_methods


async def run_payment_test() -> str:
    agent = Agent(
        name="PaymentAgentTest",
        instructions=(
            "Call check_payment_methods once for a question about accepted payment methods. "
            "Return only the tool result."
        ),
        tools=[check_payment_methods],
        model=groq_model,
    )
    result = await Runner.run(
        agent,
        "What payment methods can I use?",
    )
    return str(result.final_output)


async def main() -> None:
    print("Payment result:", await run_payment_test())


if __name__ == "__main__":
    asyncio.run(main())
