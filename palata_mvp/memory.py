"""Стек фрагментов с перезаписью."""


class MemoryStack:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.items = [ {
            "id": "candle",
            "name": "Свеча",
            "rect": (527, 359, 16, 38),
            "phases": ["white"],
            "text": "Свеча догорает. Воск стекает на пол.",
            "repeatable": True
        },
        {
            "id": "shoes",
            "name": "Туфли",
            "rect": (814, 510, 92, 75),
            "phases": ["white"],
            "text": "Чьи-то туфли. Стоят слишком ровно, будто ждут.",
            "repeatable": True
        },
        {
            "id": "painting_1",
            "name": "Картина 1",
            "rect": (814, 510, 92, 75),
            "phases": ["white"],
            "text": "На картине что-то нарисовано, но краски расплылись.",
            "repeatable": True
        },
        {
            "id": "painting_2",
            "name": "Картина 2",
            "rect": (241, 75, 94, 280),
            "phases": ["white"],
            "text": "Портрет. Лицо кем-то старательно стерто.",
            "repeatable": True
        },]  # list[{"id": str, "display_name": str}]

    def add(self, frag_id, display_name=None):
        """Возвращает None если добавлено.
        Иначе возвращает список текущих фрагментов (значит стек полон — нужно меню).
        Если такой id уже есть — возвращает "already" (не None), вызывающий игнорирует."""
        for it in self.items:
            if it["id"] == frag_id:
                return "already"
        item = {"id": frag_id, "display_name": display_name or frag_id}
        if len(self.items) < self.capacity:
            self.items.append(item)
            return None
        return list(self.items)

    def force_add(self, frag_id, display_name=None):
        """Добавляет без меню (используется после ручного выбора)."""
        for it in self.items:
            if it["id"] == frag_id:
                return
        self.items.append({"id": frag_id, "display_name": display_name or frag_id})

    def remove(self, frag_id):
        for i, it in enumerate(self.items):
            if it["id"] == frag_id:
                del self.items[i]
                return True
        return False

    def has(self, frag_id):
        return any(it["id"] == frag_id for it in self.items)

    def is_full(self):
        return len(self.items) >= self.capacity

    def clear(self):
        self.items = []

    def to_save(self):
        return [{"id": it["id"], "display_name": it["display_name"]} for it in self.items]

    def from_save(self, data):
        self.items = []
        if not isinstance(data, list):
            return
        for d in data:
            if isinstance(d, dict) and "id" in d:
                self.items.append({
                    "id": d["id"],
                    "display_name": d.get("display_name", d["id"]),
                })
  
