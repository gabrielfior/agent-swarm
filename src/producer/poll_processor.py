import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from collections import defaultdict
from typing import Dict, List

from langchain_core.messages import HumanMessage
from pydantic import BaseModel

from agent_swarm.citizen import Citizen
from agent_swarm.db import MessageDB
from agent_swarm.models import Vote, WORKER_PROMPTS
from agent_swarm.prompts import POOL_PROMPT


def process_citizen(identifier: str, query: str, db: MessageDB) -> Vote:
    """Process a single citizen's vote"""
    citizen = Citizen(identifier=identifier, db=db)
    citizen.add_message(message=HumanMessage(content=query))
    vote = citizen.invoke_ollama()

    return vote


def process_all_citizens(
    citizen_types: List[str], query: str, db: MessageDB
) -> Dict[str, Vote]:
    """Process all citizens and return their votes"""
    votes = {}
    for citizen_type in citizen_types:
        vote = process_citizen(citizen_type, query, db)
        votes[citizen_type] = vote
    return votes


def run_poll(
    query: str = None, citizen_types: List[str] = None
) -> Dict[str, Vote]:
    """Run a complete poll with all citizens"""
    if query is None:
        query = POOL_PROMPT
    if citizen_types is None:
        citizen_types = list(WORKER_PROMPTS.keys())

    # Initialize database
    db = MessageDB()

    # Process all citizens
    votes = process_all_citizens(citizen_types, query, db)

    print("All citizens processed successfully!")

    return votes


if __name__ == "__main__":
    # Run the poll with default settings
    votes = run_poll()
    print(f"votes: {votes}")
