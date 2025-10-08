import asyncio
from collections import defaultdict
from agent_swarm.citizen import Citizen
from agent_swarm.config import APIKeys
from agent_swarm.models import POOL_PROMPT
from agent_swarm.profile_handler import ProfileHandler
from langchain_core.messages.human import HumanMessage
from loguru import logger


async def main() -> None:
    profile_handler = ProfileHandler()
    profiles = profile_handler.get_profiles()
    votes = []
    vote_prompt = HumanMessage(content=POOL_PROMPT)
    tasks = []
    for profile in profiles:
        citizen_type = profile.profile_identifier
        citizen = Citizen(profile=profile)
        logger.info(f"Creating vote task for {citizen_type}")
        tasks.append(citizen.vote(user_prompt=vote_prompt))
    
    votes = await asyncio.gather(*tasks)
    votes_per_candidate = defaultdict(int)
    for vote in votes:
        votes_per_candidate[vote.candidate] += 1
    print(f"votes per candidate: {votes_per_candidate}")


if __name__ == "__main__":
    asyncio.run(main())
