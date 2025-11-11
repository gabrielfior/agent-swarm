import asyncio
from collections import defaultdict
from agent_swarm.citizen import Citizen
from agent_swarm.config import APIKeys
from agent_swarm.profile_handler import ProfileHandler
from langchain_core.messages.human import HumanMessage
from loguru import logger


async def main() -> None:
    profile_handler = ProfileHandler()
    profiles = profile_handler.get_profiles()

    question = "Would you be in favor of a more liberal drug policy?"

    tasks = []
    for profile in profiles:
        citizen_type = profile.profile_identifier
        citizen = Citizen(profile=profile)
        logger.info(f"Querying citizen: {citizen_type}")
        tasks.append(citizen.vote(user_prompt=HumanMessage(content=question)))
    
    responses = await asyncio.gather(*tasks)

    for profile, response in zip(profiles, responses):
        print(f"Response from {profile.profile_identifier}: {response.candidate}")



if __name__ == "__main__":
    asyncio.run(main())
