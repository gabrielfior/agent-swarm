import os
from abc import ABC, abstractmethod
from typing import List, Dict, Any

from langchain_core.messages import BaseMessage
from mem0 import Memory
from tinydb import TinyDB


#os.environ["OPENAI_API_KEY"] = "your-api-key"  # for embedder


class BaseMessageDB(ABC):
    """Abstract base class for message database implementations."""

    @abstractmethod
    def get_all(self, llm_id: str) -> List[Dict[str, Any]]:
        """Retrieve all messages for a given LLM ID.

        Args:
            llm_id: The ID of the LLM to retrieve messages for.

        Returns:
            A list of message dictionaries.
        """
        pass

    @abstractmethod
    def insert(self, llm_id: str, items: List[BaseMessage]) -> None:
        """Insert multiple messages for a given LLM ID.

        Args:
            llm_id: The ID of the LLM to insert messages for.
            items: List of BaseMessages to insert.
        """
        pass

    @abstractmethod
    def truncate(self, llm_id: str) -> None:
        """Remove all messages for a given LLM ID.

        Args:
            llm_id: The ID of the LLM whose messages should be removed.
        """
        pass


class MessageDB(BaseMessageDB):
    def __init__(self) -> None:
        self.db = TinyDB("db.json")

    def get_all(self, llm_id: str) -> List[Dict[str, Any]]:
        table = self.db.table(llm_id)
        return table.all()

    def insert(self, llm_id: str, items: List[BaseMessage]) -> None:
        table = self.db.table(llm_id)
        table.insert_multiple([i.model_dump() for i in items])

    def truncate(self, llm_id: str) -> None:
        table = self.db.table(llm_id)
        table.truncate()


class FaissDB(BaseMessageDB):
    def __init__(self) -> None:
        self.db = Faiss()
    
    def get_all(self, llm_id: str) -> List[Dict[str, Any]]:
        return self.db.get_all(llm_id)
    
    def insert(self, llm_id: str, items: List[BaseMessage]) -> None:
        self.db.insert(llm_id, items)
    
    def truncate(self, llm_id: str) -> None:
        self.db.truncate(llm_id)

class Mem0DB(BaseMessageDB):
    def __init__(self) -> None:
        config = {
            "llm": {
                "provider": "ollama",
                "config": {
                    # "model": "mixtral:8x7b",
                    "model": "sadiq-bd/llama3.2-3b-uncensored:latest",
                },
            },
            "embedder": {
                "provider": "ollama",
                "config": {"model": "mxbai-embed-large"},
            },
            "vector_store": {
                "provider": "chroma",
                "config": {
                    "collection_name": "mem0",
                    "path": "chroma_db",
                },
            },
        }

        self.memory = Memory.from_config(config)

    def get_all(self, llm_id: str) -> List[Dict[str, Any]]:
        data = self.memory.get_all(agent_id=llm_id)
        return data["results"]

    def insert(self, llm_id: str, items: List[BaseMessage]) -> None:
        # For a user
        serialized_items = [{"role": i.type, "content": i.content} for i in items]
        result = self.memory.add(serialized_items, agent_id=llm_id, infer=False)
        print(result)

    def truncate(self, llm_id: str) -> None:
        self.memory.delete_all(agent_id=llm_id)
