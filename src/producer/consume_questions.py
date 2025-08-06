import pika
import queue

from langchain_core.messages import HumanMessage
from pydantic import BaseModel

from agent_swarm.citizen import Citizen
from agent_swarm.db import MessageDB, Mem0DB

event_queue = queue.Queue()


class QueryEvent(BaseModel):
    query: str
    identifier: str


def process_query(query_request: QueryEvent) -> None:
    """Processes query and stores in messages DB"""
    # db = MessageDB()
    db = Mem0DB()
    citizen = Citizen(identifier=query_request.identifier, db=db)
    citizen.add_message(message=HumanMessage(content=query_request.query))
    vote = citizen.invoke_ollama()
    print(vote)


def on_message(channel, method_frame, _, body):
    query_request = QueryEvent.model_validate_json(body.decode())
    process_query(query_request)
    channel.basic_ack(delivery_tag=method_frame.delivery_tag)


if __name__ == "__main__":
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost", port=5672)
    )
    channel = connection.channel()
    channel.basic_consume("event_queue", on_message)
    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        channel.stop_consuming()
    connection.close()
