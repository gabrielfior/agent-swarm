from typing import TypeVar

from langchain_core.messages import (
    BaseMessage,
    convert_to_messages,
)
from langchain_ollama import ChatOllama
from langchain_ollama.llms import OllamaLLM
from pydantic import BaseModel

from src.agent_swarm.db import MessageDB
from src.agent_swarm.models import Vote

T = TypeVar("T")
M = TypeVar("M", bound=BaseModel)


class Citizen:

    def __init__(self, identifier: str, db: MessageDB) -> None:
        # self.messages = messages if messages else self.init_empty_messages()
        # self.model = OllamaLLM(model="sadiq-bd/llama3.2-3b-uncensored:latest")
        self.model = OllamaLLM(model="llama3.2:latest")
        self.identifier = identifier
        self.db = db

    # def invoke(self, question: str, output_parser_object: type[M]) -> M:
    #     parser = PydanticOutputParser(pydantic_object=output_parser_object)
    #     prompt = PromptTemplate(
    #         template="Answer the user query.\n{query}\n{format_instructions}",
    #         input_variables=["query"],
    #         partial_variables={"format_instructions": parser.get_format_instructions()},
    #     )
    #     # prompt = ChatPromptTemplate.from_messages(messages=self.messages + [HumanMessage(content=question)])
    #     # chain = prompt | self.model | parser
    #     chain = prompt | self.model
    #     vote_raw = chain.invoke({"query": question})
    #     # ToDo - Model_validate not working because model doesn't want to take a position.
    #     #  Try asking nicely, e.g. who do you identify yourself the most with?
    #     return Vote.model_validate(vote_raw)

    def initialize_citizen(self, system_prompt: BaseMessage):
        self.db.truncate(self.identifier)
        self.db.insert(self.identifier, [system_prompt.model_dump()])

    def add_message(self, message: BaseMessage) -> None:
        self.db.insert(self.identifier, [message.model_dump()])

    def invoke_ollama(self) -> Vote:
        items = self.db.get_all(llm_id=self.identifier)
        messages = convert_to_messages(items)
        llm = ChatOllama(
            model="sadiq-bd/llama3.2-3b-uncensored:latest",
            temperature=1.0,
            format=Vote.model_json_schema(),
        )
        response = llm.invoke(messages)
        vote = Vote.model_validate_json(response.content)
        return vote
