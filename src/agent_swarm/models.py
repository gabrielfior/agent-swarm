from pydantic import BaseModel, Field

from agent_swarm.prompts import *

WORKER_PROMPTS = {
    "teacher": TEACHER_PROMPT,
    "financial_advisor": FINANCIAL_ADVISOR_PROMPT,
    "uber_driver": UBER_DRIVER_PROMPT,
}


class Vote(BaseModel):
    candidate: str
    reasoning: str


class VoteResult(BaseModel):
    citizen: str
    vote: Vote


class Profile(BaseModel):
    """Pydantic model for agent profiles loaded from YAML files."""

    profile_identifier: str = Field(
        ..., description="Unique identifier for the profile", min_length=1
    )
    prompt: str = Field(
        ...,
        description="The system prompt that defines the agent's behavior and characteristics",
        min_length=1,
    )

    class Config:
        """Pydantic configuration."""

        str_strip_whitespace = True
        validate_assignment = True
