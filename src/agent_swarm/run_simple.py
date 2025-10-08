import asyncio
from agent_swarm.citizen import Citizen
from agent_swarm.config import APIKeys
from agent_swarm.models import POOL_PROMPT, WORKER_PROMPTS
from agent_swarm.profile_handler import ProfileHandler
from langchain_core.messages.human import HumanMessage
from loguru import logger


async def main() -> None:
    profile_handler = ProfileHandler()
    profiles = profile_handler.get_profiles()
    votes = []
    vote_prompt = HumanMessage(content=POOL_PROMPT)
    for profile in profiles:
        citizen_type = profile.profile_identifier
        citizen = Citizen(profile=profile)
        logger.info(f"Voting for {citizen_type}")
        vote = await citizen.vote(user_prompt=vote_prompt)
        votes.append(vote)

    print(f"vote results: {votes}")


if __name__ == "__main__":
    asyncio.run(main())
