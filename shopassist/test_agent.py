import asyncio

from shopassist.agent import run_once
from shopassist.router import build_triage_routed_agents


async def main() -> None:
    agent = build_triage_routed_agents()
    for request in (
        "What payment methods do you accept?",
        "Please look up order A123-456.",
        "I received a damaged item.",
        "How long does standard delivery take?",
    ):
        print(request)
        print(await run_once(agent, request))


if __name__ == "__main__":
    asyncio.run(main())
