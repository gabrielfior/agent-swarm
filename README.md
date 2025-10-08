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


----
## Data sources for brazilian election data

- Profile of voters -> https://dadosabertos.tse.jus.br/dataset/eleitorado-2022
(does not include vote)
- Election results (https://dadosabertos.tse.jus.br/dataset/resultados-2022)

- Resultados por zona (achar dados fonte)
https://especiaisg1.globo/go/goias/eleicoes/2022/mapas/apuracao-zona-eleitoral-presidente/anapolis/2-turno/

Correct file to find election results
votacao_secao_2022_BR


How to combine both?
- Pegar uma secao do AC, definir eleitores como set(voter_data)
    VoterData = age, race, etc
- Pegar resultado (votos Lula, votos Bolsonaro)
- Run LLM checks, generate N votes
- Compare error N vs reference
- Do this for all sections
- Report an overall error

Further ideas
->  Host model on AWS Bedrock for serving deployed versions
-> Use AWS Sagemaker for MLOps