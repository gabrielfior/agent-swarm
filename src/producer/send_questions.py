import json

import pika

from agent_swarm.models import WORKER_PROMPTS
from agent_swarm.prompts import POOL_PROMPT

if __name__ == "__main__":
    # ToDo - Send to one user only
    # ToDo - Send to entire crew, return all votes

    # Connect to RabbitMQ
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost", port=5672)
    )
    channel = connection.channel()

    # Declare a queue
    channel.queue_declare(queue="event_queue")

    # Send messages
    for citizen_type, _ in WORKER_PROMPTS.items():
        message = {"identifier": citizen_type, "query": POOL_PROMPT}
        channel.basic_publish(
            exchange="",
            routing_key="event_queue",
            body=json.dumps(message),
            properties=pika.BasicProperties(
                content_type="application/json"  # Indicate JSON format
            ),
        )
        print(f"Sent: {message}")

    # Close connection
    connection.close()
