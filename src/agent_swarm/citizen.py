from typing import TypeVar, Any

from langchain.chains.question_answering.map_rerank_prompt import output_parser
from langchain_core.output_parsers import PydanticOutputParser

from agent_swarm.config import APIKeys
from langchain_core import messages
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    BaseMessage,
    convert_to_messages,
    SystemMessage,
)
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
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

        # self.model = OllamaLLM(model="sadiq-bd/llama3.2-3b-uncensored:latest")
        # self.model = OllamaLLM(model="llama3.2:latest")
        self.identifier = identifier
        # self.db = db
        # self.initialize_agent()
        self.messages = [
            SystemMessage(content=CITIZEN_PROMPTS[identifier]),
        ]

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
            # model="gemma3:4b",
            temperature=1.0,
            format=Vote.model_json_schema(),
            timeout=20,
        )
        response = llm.invoke(messages)
        self.db.insert(self.identifier, [response])
        vote = Vote.model_validate_json(response.content)
        return vote

    async def vote(self, user_prompt: BaseMessage) -> Vote:
        openai_api_key = APIKeys().OPENAI_API_KEY
        #     llm = ChatOpenAI(
        # model="gpt-5-nano",
        # temperature=0.7,
        # timeout=30,
        # api_key=openai_api_key,
        # )
        template_str = """{citizen_system_prompt}
        Your task is to respond to the user's query by providing a single, valid JSON object that conforms to the schema below.

        {format_instructions}

        DO NOT output any other text, explanation, or markdown formatting. Your entire response must be ONLY the JSON object.

        User's Query:
        {query}
        """
        citizen_system_prompt = CITIZEN_PROMPTS[self.identifier]
        parser = PydanticOutputParser(pydantic_object=Vote)
        prompt = PromptTemplate(
            template=template_str,
            input_variables=["query", "citizen_system_prompt"],
            partial_variables={"format_instructions": parser.get_format_instructions()},
        )

        llm = ChatOllama(
            model="qwen2.5-coder:latest",  # "gemma3:4b",
            temperature=0.7,
        )

        chain = prompt | llm | parser

        vote: Vote = await chain.ainvoke(
            {"query": user_prompt, "citizen_system_prompt": citizen_system_prompt}
        )

        return vote
