"""Константы проекта. Меняй здесь — движок не трогаем."""
import os

SCREEN_W = 1280
SCREEN_H = 720

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

DIALOG_ALPHA = 215
DIALOG_H = 100
DIALOG_MARGIN = 8

FPS = 30

# Таймер моргания (в секундах)
BLINK_MIN_S = 25.0
BLINK_MAX_S = 70.0

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_PATH = os.path.join(BASE_DIR, "save.json")

VERSION = "0.1.0-mvp"

# Последовательность фаз
PHASE_NEXT = {"white": "red", "red": "black", "black": "white"}

VOICE_COLORS = {
    "white": WHITE,
    "red": RED,
    "black": BLACK,
}

TEXT_SPEEDS = {
    "slow": 25.0,
    "medium": 55.0,
    "fast": 120.0,
}

# Клавиши для отладки (работают всегда)
KEY_DEBUG_BLINK = 98   # b
KEY_DEBUG_FLAGS = 102  # f
KEY_DEBUG_STATE = 115  # s
KEY_DEBUG_RESET = 114  # r  
