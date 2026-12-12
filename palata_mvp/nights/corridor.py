"""КОРИДОР — только откалиброванные двери и выход."""

NIGHT_DATA = {
    "id": "corridor",
    "title": "Коридор",
    "start_phase": "white",
    "memory_capacity": 5,
    "bg": "corridor.png",

    "stages": [
        {
            "phase": "white",
            "enter_actions": ["once:corridor_intro_seen:start_dialogue:intro_corridor"],
            "end_flag": "act1_door_done",
        },
    ],

    "items": [
        # 1. Левая дверь
        {
            "id": "door_left",
            "name": "Дверь слева",
            "rect": (397, 93, 46, 551),
            "phases": ["white"],
            "text": 'Эта дверь заперта, хорошо что {glitch} не дома',
            "repeatable": True,
        },

        # 2. Дверь в ванную
        {
            "id": "bathroom_door",
            "name": "Дверь в ванную",
            "rect": (938, 78, 66, 618),
            "phases": ["white"],
            "dialogue": "bathroom_ask",
        },

        # 3. Выход — темный коридор
        {
            "id": "hallway",
            "name": "Темный коридор",
            "rect": (667, 172, 137, 195),
            "phases": ["white"],
            "text": "Коридор уходит в темноту...",
            "on_click": ["flag:act1_door_done"],
            "repeatable": True,
        },

        # 4. Свеча
        {
            "id": "candle",
            "name": "Свеча",
            "rect": (527, 355, 15, 44),
            "phases": ["white"],
            "text": "Свеча догорает. Воск стекает на пол.",
            "repeatable": True,
        },

        # 5. Туфли
        {
            "id": "shoes",
            "name": "Туфли",
            "rect": (816, 509, 97, 79),
            "phases": ["white"],
            "text": "Чьи-то туфли. Стоят слишком ровно, будто ждут.",
            "repeatable": True,
        },

        # 6. Картина 1
        {
            "id": "painting_1",
            "name": "Картина 1",
            "rect": (79, 16, 143, 376),
            "phases": ["white"],
            "text": "На картине что-то нарисовано, но краски расплылись.",
            "repeatable": True,
        },

        # 7. Картина 2
        {
            "id": "painting_2",
            "name": "Картина 2",
            "rect": (239, 74, 101, 293),
            "phases": ["white"],
            "text": "Портрет. Лицо кем-то старательно стерто.",
            "repeatable": True,
        },
    ],

    "dialogues": {
        "intro_corridor": {
            "nodes": [
                {"text": "Коридор кажется бесконечным. Свет мигает.",
                 "speaker": "???", "end": False, "next": 1},
                {"text": "Я не помню, как здесь оказалась. И почему так тихо.",
                 "speaker": "???", "end": False, "next": 2},
                {"text": "Нужно найти выход. Или то, что его заменит.",
                 "speaker": "???", "end": True},
            ],
        },
        "bathroom_ask": {
            "nodes": [
                {"text": "Надо умыться хотя бы... Точно хочу ли я в ванную?",
                 "speaker": "???",
                 "choices": [
                     {"color": "white", "text": "Да", "next": 1},
                     {"color": "black", "text": "Нет", "next": 2},
                 ]},
                {"text": "Ты идёшь в ванную.", "end": True,
                 "exit_actions": ["jump:bathroom"]},
                {"text": "Ты остаёшься в коридоре.", "end": True},
            ],
        },
    },

    "dream": {
        "screens": [{"text": "Конец первого акта."}],
    },
    "dream_black": True,
}