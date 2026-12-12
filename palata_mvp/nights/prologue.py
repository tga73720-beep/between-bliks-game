"""ПРОЛОГ: Комната с монологами и переходом в коридор."""

NIGHT_DATA = {
    "id": "prologue",
    "title": "Пролог",
    "start_phase": "white",
    "memory_capacity": 5,

    "intro_screens": [
        {"text": "Ты никогда не был человеком."},
        {"text": "Ты даже не умеешь мыслить, и хоть как-то думать."},
        {"text": "Ты — просто лекарство. Твоего сознания не существует."},
    ],

    "stages": [
        {
            "phase": "white",
            "enter_actions": ["start_dialogue:intro_medicine"],
            "end_flag": "prologue_door_done",
        },
    ],

    "items": [
        {"id": "painting", "name": "Картина", "rect": (924, 123, 218, 250),
         "phases": ["white"], "dialogue": "painting_look"},

        {"id": "door_before", "name": "Дверь", "rect": (524, 146, 230, 383),
         "phases": ["white"], "hidden_if": "prologue_painting_done",
         "text": "Что-то важное сначала. Картина?"},

        {"id": "door", "name": "Дверь", "rect": (524, 146, 230, 383),
         "phases": ["white"], "visible_if": "prologue_painting_done",
         "dialogue": "door_exit"},

        {"id": "table", "name": "Стол", "rect": (916, 409, 250, 168),
         "phases": ["white"], "text": "Стол перевернут. Кто-то очень торопился уйти.",
         "repeatable": True},

        {"id": "chair", "name": "Стул", "rect": (845, 506, 190, 105),
         "phases": ["white"], "text": "Стул опрокинут. Кто-то уходил в спешке.",
         "repeatable": True},

        {"id": "pillow", "name": "Подушка", "rect": (458, 577, 72, 96),
         "phases": ["white"], "text": "Подушка на полу. Холодная.",
         "repeatable": True},

        {"id": "paper1", "name": "Смятая бумажка", "rect": (771, 505, 42, 52),
         "phases": ["white"], "text": "Какая-то схема. Ничего не понятно.",
         "repeatable": True},

        {"id": "paper2", "name": "Смятая бумажка", "rect": (1189, 528, 24, 35),
         "phases": ["white"], "text": "Слова стерлись. Остались только царапины.",
         "repeatable": True},

        {"id": "paper3", "name": "Смятая бумажка", "rect": (910, 632, 41, 45),
         "phases": ["white"], "text": "«Не оборачивайся». Почерк кажется знакомым.",
         "repeatable": True},

        {"id": "paper4", "name": "Смятая бумажка", "rect": (731, 584, 40, 44),
         "phases": ["white"], "text": "Этот лист пуст. Абсолютно пуст.",
         "repeatable": True},

        {"id": "paper5", "name": "Смятая бумажка", "rect": (502, 530, 29, 33),
         "phases": ["white"], "text": "Кто-то скомкал её в ярости.",
         "repeatable": True},

        {"id": "red_book", "name": "Красная книга", "rect": (524, 665, 107, 54),
         "phases": ["white"], "text": "Обложка обожжена. Страницы слиплись.",
         "repeatable": True},

        {"id": "black_book", "name": "Чёрная книга", "rect": (663, 635, 102, 71),
         "phases": ["white"], "text": "Чёрная книга. Страницы пусты.",
         "repeatable": True},

        {"id": "note_under_book", "name": "Записка", "rect": (769, 653, 40, 49),
         "phases": ["white"], "text": "Клочок. Слова стёрты.",
         "repeatable": True},

        {"id": "note_right", "name": "Записка", "rect": (1063, 585, 79, 43),
         "phases": ["white"], "text": "Выписка из больницы, не хочу туда возращаться.",
         "repeatable": True},

        {"id": "note_left", "name": "Записка", "rect": (548, 547, 77, 27),
         "phases": ["white"], "text": "Рецепт от врача, чернила размазаны, буквы не видно.",
         "repeatable": True},

        {
            "id": "bed", "name": "Кровать",
            "poly": [
                (249, 378), (283, 391), (330, 402), (359, 407),
                (395, 405), (426, 399), (454, 391), (474, 382),
                (488, 377), (491, 531), (480, 549), (496, 565),
                (499, 576), (505, 576), (511, 577), (522, 579),
                (529, 583), (538, 588), (544, 591), (549, 593),
                (553, 593), (556, 593), (559, 595), (557, 603),
                (553, 604), (551, 615), (549, 620), (543, 633),
                (531, 642), (520, 654), (506, 658), (488, 656),
                (465, 653), (450, 646), (439, 637), (430, 640),
                (425, 645), (423, 660), (421, 707), (398, 713),
                (396, 696), (99, 696), (92, 714), (67, 716),
                (66, 474), (87, 478), (114, 485), (143, 497),
                (172, 503), (176, 495), (190, 492), (200, 483),
                (210, 474), (233, 473), (249, 459), (249, 377),
            ],
            "phases": ["white"], "text": "Смятая. Простыни пахнут железом.",
            "repeatable": True,
        },
    ],

    "dialogues": {
        "intro_medicine": {
            "nodes": [
                {"text": "Мое новое лекарство мне не помогает.",
                 "speaker": "???", "end": False, "next": 1},
                {"text": "Интересно, что лучше — чтобы это все закончилось, или...",
                 "speaker": "???", "end": False, "next": 2},
                {"text": "Впрочем, не важно.",
                 "speaker": "???", "end": True},
            ],
        },
        "painting_look": {
            "nodes": [
                {"text": "Не люблю эту картину. Напоминает мне о...",
                 "speaker": "???", "end": False, "next": 1},
                {"text": "Не важно.", "speaker": "???", "end": True,
                 "exit_actions": ["flag:prologue_painting_done"]},
            ],
        },
        "door_exit": {
            "nodes": [
                {"text": "Дверь скрипит. За ней — темнота.",
                 "speaker": "???", "end": True,
                 "exit_actions": ["flag:prologue_door_done"]},
            ],
        },
    },

    "dream": {
        "screens": [{"text": "Ты открываешь глаза."}],
    },
    "dream_black": True,
}