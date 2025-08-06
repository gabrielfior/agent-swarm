from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from agent_swarm.db import Mem0DB
from citizen import Citizen
from db import MessageDB
from models import VoteResult, WORKER_PROMPTS
from src.agent_swarm.prompts import (
    POOL_PROMPT,
)


if __name__ == "__main__":
    # db = MessageDB()
    db = Mem0DB()

    ##### Initialize
    for citizen_type, prompt in WORKER_PROMPTS.items():
        citizen = Citizen(identifier=citizen_type, db=db)
        citizen.initialize_agent()
    #############

    ###### Run queries
    vote_results: list[VoteResult] = []
    for citizen_type, _ in WORKER_PROMPTS.items():
        citizen = Citizen(identifier=citizen_type, db=db)
        citizen.add_message(message=HumanMessage(content=POOL_PROMPT))
        vote = citizen.invoke_ollama()
        vote_results.append(VoteResult(vote=vote.model_dump(), citizen=citizen_type))
    print(vote_results)
