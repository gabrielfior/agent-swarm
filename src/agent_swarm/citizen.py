from typing import TypeVar, Any

from langchain_core.messages import (
    BaseMessage,
    convert_to_messages,
    SystemMessage,
)
from langchain_ollama import ChatOllama
from langchain_ollama.llms import OllamaLLM
from pydantic import BaseModel

from agent_swarm.prompts import CITIZEN_PROMPTS
from agent_swarm.db import MessageDB, BaseMessageDB
from agent_swarm.models import Vote

T = TypeVar("T")
M = TypeVar("M", bound=BaseModel)


class Citizen:

    def __init__(self, identifier: str, db: BaseMessageDB) -> None:
        # self.messages = messages if messages else self.init_empty_messages()
        # self.model = OllamaLLM(model="sadiq-bd/llama3.2-3b-uncensored:latest")
        # self.model = OllamaLLM(model="llama3.2:latest")
        self.identifier = identifier
        self.db = db
        self.initialize_agent()

    def initialize_agent(self):
        if not self.db.get_all(self.identifier):
            system_prompt = CITIZEN_PROMPTS[self.identifier]
            self.db.insert(self.identifier, [SystemMessage(content=system_prompt)])

    def add_message(self, message: BaseMessage) -> None:
        self.db.insert(self.identifier, [message])

    def assert_content_inside_messages(
        self, messages: dict[str, Any]
    ) -> list[dict[str, Any]]:
        new_messages = []
        for i in messages:
            if "content" not in i and "memory" in i:
                i["content"] = i["memory"]
            new_messages.append(i)
        return new_messages

    def invoke_ollama(self) -> Vote:
        items = self.db.get_all(llm_id=self.identifier)
        # must contain content
        messages = self.assert_content_inside_messages(items)
        messages = convert_to_messages(items)
        llm = ChatOllama(
            model="sadiq-bd/llama3.2-3b-uncensored:latest",
            temperature=1.0,
            format=Vote.model_json_schema(),
            timeout=20,
        )
        response = llm.invoke(messages)
        self.db.insert(self.identifier, [response])
        vote = Vote.model_validate_json(response.content)
        return vote
