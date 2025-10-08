from pydantic import BaseModel, Field

from agent_swarm.prompts import *


class Vote(BaseModel):
    candidate: str
    reasoning: str


class Profile(BaseModel):
    """Pydantic model for agent profiles loaded from YAML files."""

    class Config:
        """Pydantic configuration."""

        str_strip_whitespace = True
        validate_assignment = True

    profile_identifier: str = Field(
        ..., description="Unique identifier for the profile", min_length=1
    )
    prompt: str = Field(
        ...,
        description="The system prompt that defines the agent's behavior and characteristics",
        min_length=1,
    )
