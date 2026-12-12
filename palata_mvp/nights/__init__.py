"""Реестр ночей."""
from . import prologue, corridor, bathroom

NIGHTS = {
    "prologue": prologue.NIGHT_DATA,
    "corridor": corridor.NIGHT_DATA,
    "bathroom": bathroom.NIGHT_DATA,
}

# bathroom НЕ в порядке прохождения — это боковая сцена через jump:
NIGHT_ORDER = ["prologue", "corridor"]


def get_night(night_id):
    return NIGHTS.get(night_id)


def get_next_night(current_id):
    if current_id is None:
        return "prologue"
    try:
        idx = NIGHT_ORDER.index(current_id)
    except ValueError:
        return None
    if idx + 1 < len(NIGHT_ORDER):
        return NIGHT_ORDER[idx + 1]
    return None


def get_first_night():
    return NIGHT_ORDER[0] if NIGHT_ORDER else None


__all__ = [
    "NIGHTS", "NIGHT_ORDER",
    "get_night", "get_next_night", "get_first_night",
]