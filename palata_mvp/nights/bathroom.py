"""ВАННАЯ — сцена-заглушка."""

NIGHT_DATA = {
    "id": "bathroom",
    "title": "Ванная",
    "start_phase": "white",
    "memory_capacity": 5,
    "bg": "bathroom.png",

    "stages": [
        {
            "phase": "white",
            "enter_actions": ["start_dialogue:intro_bathroom"],
        },
    ],

    "items": [
        {"id": "exit_door", "name": "Дверь",
         "rect": (524, 146, 230, 383),
         "phases": ["white"],
         "text": "Ты возвращаешься в коридор.",
         "on_click": ["jump:corridor"],
         "repeatable": True},
    ],

    "dialogues": {
        "intro_bathroom": {
            "nodes": [
                {"text": "Здесь пахнет сыростью. Зеркало запотело.",
                 "speaker": "???", "end": True},
            ],
        },
    },
}