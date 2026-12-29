"""Стек фрагментов с перезаписью."""


class MemoryStack:
    def __init__(self, capacity=5):
        self.capacity = capacity
        # Стек стартует пустым.
        # Каждый элемент — {"id": str, "display_name": str}
        self.items = []

    def add(self, frag_id, display_name=None):
        """Возвращает None если добавлено.
        Иначе возвращает список текущих фрагментов (значит стек полон — нужно меню).
        Если такой id уже есть — возвращает "already"."""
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
        """Безопасная сериализация: не падает, даже если в items попал мусор."""
        out = []
        for it in self.items:
            if not isinstance(it, dict):
                continue
            fid = it.get("id")
            if not fid:
                continue
            out.append({
                "id": fid,
                "display_name": it.get("display_name") or it.get("name") or fid,
            })
        return out

    def from_save(self, data):
        self.items = []
        if not isinstance(data, list):
            return
        for d in data:
            if isinstance(d, dict) and d.get("id"):
                fid = d["id"]
                name = d.get("display_name") or d.get("name") or fid
                self.items.append({"id": fid, "display_name": name})