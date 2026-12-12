import json
import os
import time
import config

def get_path(slot):
    if slot == 0:
        return os.path.join(config.BASE_DIR, "save_auto.json") # Автосейв
    return os.path.join(config.BASE_DIR, f"save_{slot}.json")

def _default():
    return {
        "version": config.VERSION,
        "current_night": None,
        "completed_nights": [],
        "flags": {"whiteTrust": 0, "redTrust": 0, "blackTruth": 0, "whiteMuted": False},
        "memory_stack": [],
        "seen_items": {},
        "settings": {"text_speed": "medium", "debug": False, "screen_mode": 0},
        "prologue_done": False,
        "timestamp": 0
    }

def _normalize(data):
    base = _default()
    if not isinstance(data, dict): return base
    for k, v in data.items(): base[k] = v
    for k in ("flags", "settings"):
        if not isinstance(base.get(k), dict): base[k] = _default()[k]
        else:
            merged = dict(_default()[k]); merged.update(base[k]); base[k] = merged
    if not isinstance(base.get("memory_stack"), list): base["memory_stack"] = []
    if not isinstance(base.get("seen_items"), dict): base["seen_items"] = {}
    if not isinstance(base.get("completed_nights"), list): base["completed_nights"] = []
    return base

def load(slot=0):
    path = get_path(slot)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return _normalize(json.load(f))
    except (FileNotFoundError, json.JSONDecodeError, OSError, ValueError):
        return _default()

def save(data, slot=0):
    path = get_path(slot)
    data["timestamp"] = time.time()
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError:
        pass

def reset(slot=0):
    path = get_path(slot)
    try:
        if os.path.exists(path):
            os.remove(path)
    except OSError:
        pass
    return _default()

def has_save(slot=0):
    return os.path.exists(get_path(slot))

def get_save_info(slot):
    """Возвращает словарь с информацией для отображения в меню слотов."""
    path = get_path(slot)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return {
                "night": data.get("current_night", "Неизвестно"),
                "time": data.get("timestamp", 0)
            }
    except Exception:
        return None