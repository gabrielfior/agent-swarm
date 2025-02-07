# Agent swarm

Locally start tons of agents and have an easy interface to ask all of them a question and get replies back.

# ToDo

[ ] Configure series of workers, each with its own state and memory
[ ] Store LLM state in a DB
[ ] Future - consider adding mem0 for shared memory between processes (https://docs.mem0.ai/integrations/langchain)


-----
### Run scripts using pub/sub

- Start RabbitMQ using Docker `docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:management`
- Open 2 terminals
- On the first, run `uv run src/producer/consume_questions.py`
- On the second (while the first is running), run `uv run src/producer/send_questions.py`