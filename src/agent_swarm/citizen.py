from typing import TypeVar, Any

from langchain_core.output_parsers import PydanticOutputParser

from agent_swarm.config import APIKeys
from langchain_core import messages
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    BaseMessage,
    SystemMessage,
)
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_ollama.llms import OllamaLLM
from pydantic import BaseModel

from agent_swarm.profile_handler import Profile
from agent_swarm.models import Vote
from agent_swarm.db import Mem0DB

T = TypeVar("T")
M = TypeVar("M", bound=BaseModel)


class Citizen:
    def __init__(self, profile: Profile) -> None:
        # self.model = OllamaLLM(model="sadiq-bd/llama3.2-3b-uncensored:latest")
        # self.model = OllamaLLM(model="llama3.2:latest")
        self.profile = profile
        self.memory = Mem0DB()

    async def vote(self, user_prompt: BaseMessage) -> Vote:
        history = self.memory.get_all(llm_id=self.profile.profile_identifier)

        template_str = """{citizen_system_prompt}

        Here is your conversation history:
        {history}
        
        Your task is to respond to the user's query by providing a single, valid JSON object that conforms to the schema below.

        {format_instructions}

        DO NOT output any other text, explanation, or markdown formatting. Your entire response must be ONLY the JSON object.

        User's Query:
        {query}
        """
        parser = PydanticOutputParser(pydantic_object=Vote)
        prompt = PromptTemplate(
            template=template_str,
            input_variables=["query", "citizen_system_prompt"],
            partial_variables={"format_instructions": parser.get_format_instructions()},
        )

        llm = ChatOllama(
            model="mistral-small3.2",  # "gemma3:4b",
            temperature=0.7,
        )

        chain = prompt | llm | parser

        vote: Vote = await chain.ainvoke(
            {
                "query": user_prompt,
                "citizen_system_prompt": self.profile.prompt,
                "history": history,
            }
        )

        self.memory.insert(
            llm_id=self.profile.profile_identifier, items=[user_prompt, vote]
        )

        return vote
