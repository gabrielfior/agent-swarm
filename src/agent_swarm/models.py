from pydantic import BaseModel

from src.agent_swarm.prompts import *

WORKER_PROMPTS = {
    "teacher": TEACHER_PROMPT,
    "financial_advisor": FINANCIAL_ADVISOR_PROMPT,
    "uber_driver": UBER_DRIVER_PROMPT,
}


class Vote(BaseModel):
    # vote_left: bool
    # vote_right: bool
    vote: str


class VoteResult(BaseModel):
    citizen: str
    vote: Vote
