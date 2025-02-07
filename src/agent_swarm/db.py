from tinydb import TinyDB


class MessageDB:
    def __init__(self) -> None:
        self.db = TinyDB("db.json")

    def get_all(self, llm_id: str) -> list[dict]:
        table = self.db.table(llm_id)
        return table.all()

    def insert(self, llm_id: str, items: list[dict]) -> None:
        table = self.db.table(llm_id)
        table.insert_multiple(items)

    def truncate(self, llm_id: str) -> None:
        table = self.db.table(llm_id)
        table.truncate()
