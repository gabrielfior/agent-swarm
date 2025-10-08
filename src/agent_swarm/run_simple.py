import asyncio
from agent_swarm.citizen import Citizen
from agent_swarm.config import APIKeys
from agent_swarm.models import POOL_PROMPT, WORKER_PROMPTS
from langchain_core.messages.human import HumanMessage
from loguru import logger


async def main() -> None:

    k = APIKeys()
    print(k.OPENAI_API_KEY)

    votes = []
    vote_prompt = HumanMessage(content=POOL_PROMPT)
    for citizen_type in WORKER_PROMPTS.keys():
        citizen = Citizen(identifier=citizen_type)
        logger.info(f"Voting for {citizen_type}")
        vote = await citizen.vote(user_prompt=vote_prompt)
        votes.append(vote)

    print(f"vote results: {votes}")


if __name__ == "__main__":
    asyncio.run(main())
