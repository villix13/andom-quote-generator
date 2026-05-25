import json
import random
from typing import List, Dict, Any

class Quote:
    def __init__(self, text: str, author: str, topic: str):
        self.text = text
        self.author = author
        self.topic = topic

    def to_dict(self) -> Dict[str, Any]:
        return {"text": self.text, "author": self.author, "topic": self.topic}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Quote':
        return cls(data["text"], data["author"], data["topic"])


class QuoteManager:
    def __init__(self, predefined_quotes: List[Quote], history_file: str = "history.json"):
        self.predefined_quotes = predefined_quotes   # список всех доступных цитат
        self.history: List[Quote] = []               # история сгенерированных
        self.history_file = history_file
        self.load_history()

    def get_random_quote(self) -> Quote:
        """Выбирает случайную цитату из предопределённых и добавляет в историю."""
        quote = random.choice(self.predefined_quotes)
        self.history.append(quote)
        self.save_history()
        return quote

    def add_quote(self, text: str, author: str, topic: str) -> bool:
        """Добавляет новую цитату в предопределённый список (и потом будет доступна для генерации)."""
        if not text.strip() or not author.strip() or not topic.strip():
            return False
        new_quote = Quote(text.strip(), author.strip(), topic.strip())
        self.predefined_quotes.append(new_quote)
        # Не сохраняем в историю, только в список доступных. Но чтобы не потерять при перезапуске,
        # лучше сохранять предопределённые цитаты в отдельный JSON. Упростим: будем сохранять в тот же JSON?
        # По заданию требуется сохранять историю, а предопределённые можно загружать из списка в коде.
        # Но чтобы добавленные цитаты не исчезали, допишем сохранение/загрузку predefined_quotes.
        self._save_predefined()
        return True

    def _save_predefined(self):
        with open("predefined.json", "w", encoding="utf-8") as f:
            json.dump([q.to_dict() for q in self.predefined_quotes], f, indent=2, ensure_ascii=False)

    def _load_predefined(self):
        try:
            with open("predefined.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                self.predefined_quotes = [Quote.from_dict(d) for d in data]
        except FileNotFoundError:
            # начальный список, если файла нет
            self.predefined_quotes = [
                Quote("Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "Джон Леннон", "жизнь"),
                Quote("Будь изменением, которое ты хочешь видеть в мире.", "Махатма Ганди", "мотивация"),
                Quote("Сложнее всего начать действовать, все остальное зависит от упорства.", "Амелия Эрхарт", "успех"),
                Quote("Не ошибается лишь тот, кто ничего не делает.", "Теодор Рузвельт", "ошибки"),
                Quote("Свобода — это право на неравенство.", "Николай Бердяев", "философия"),
            ]
            self._save_predefined()

    def save_history(self):
        with open(self.history_file, "w", encoding="utf-8") as f:
            json.dump([q.to_dict() for q in self.history], f, indent=2, ensure_ascii=False)

    def load_history(self):
        try:
            with open(self.history_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.history = [Quote.from_dict(d) for d in data]
        except FileNotFoundError:
            self.history = []

    def get_filtered_history(self, author_filter: str = "", topic_filter: str = "") -> List[Quote]:
        result = self.history
        if author_filter:
            result = [q for q in result if author_filter.lower() in q.author.lower()]
        if topic_filter:
            result = [q for q in result if topic_filter.lower() in q.topic.lower()]
        return result

    def get_all_authors(self) -> List[str]:
        return sorted(set(q.author for q in self.predefined_quotes))

    def get_all_topics(self) -> List[str]:
        return sorted(set(q.topic for q in self.predefined_quotes))