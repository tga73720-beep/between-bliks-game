"""НОЧЬ 1: «МЕДСЕСТРА» — data-only."""

NIGHT_DATA = {
    "id": "night1",
    "title": "Медсестра",
    "start_phase": "white",
    "memory_capacity": 5,

    "stages": [
        {"phase": "white", "advance_flag": "night1_white_done"},
        {"phase": "red", "advance_flag": "night1_red_done"},
        {"phase": "black", "end_flag": "night1_black_done"},
    ],

    "items": [
        {"id": "cup", "name": "Чашка", "rect": (950, 430, 180, 120),
         "phases": ["white"], "dialogue": "cup_choice",
         "hidden_if": "night1_cup_taken"},

        {"id": "painting", "name": "Картина", "rect": (924, 123, 218, 250),
         "phases": ["white"],
         "text": "Ты нарисовала это в детстве. Или тебе сказали.",
         "fragment": "painting", "fragment_name": "Картина",
         "repeatable": True},

        {"id": "door", "name": "Дверь", "rect": (524, 146, 230, 383),
         "phases": ["white"], "text": "Заперта.", "repeatable": True},

        {"id": "table", "name": "Стол", "rect": (916, 409, 250, 168),
         "phases": ["white"], "text": "Стол перевернут.", "repeatable": True},

        {"id": "chair", "name": "Стул", "rect": (845, 506, 190, 105),
         "phases": ["white"],
         "text": "Здесь сидела медсестра. Она ушла.",
         "fragment": "chair", "fragment_name": "Стул",
         "repeatable": True},

        {"id": "clock", "name": "Часы", "rect": (700, 130, 60, 60),
         "phases": ["white"],
         "text": "Время здесь не идёт. Оно стоит.",
         "fragment": "clock", "fragment_name": "Часы",
         "repeatable": True},

        {"id": "pillow", "name": "Подушка", "rect": (458, 577, 72, 96),
         "phases": ["white"], "text": "Подушка на полу. Холодная.",
         "repeatable": True},

        {"id": "paper1", "name": "Смятая бумажка", "rect": (771, 505, 42, 52),
         "phases": ["white"], "text": "Какая-то схема.",
         "repeatable": True},

        {"id": "paper2", "name": "Смятая бумажка", "rect": (1189, 528, 24, 35),
         "phases": ["white"], "text": "Слова стерлись.",
         "repeatable": True},

        {"id": "paper3", "name": "Смятая бумажка", "rect": (910, 632, 41, 45),
         "phases": ["white"], "text": "«Не оборачивайся».",
         "repeatable": True},

        {"id": "paper4", "name": "Смятая бумажка", "rect": (731, 584, 40, 44),
         "phases": ["white"], "text": "Этот лист пуст.",
         "repeatable": True},

        {"id": "paper5", "name": "Смятая бумажка", "rect": (502, 530, 29, 33),
         "phases": ["white"], "text": "Кто-то скомкал её в ярости.",
         "repeatable": True},

        {"id": "red_book", "name": "Красная книга", "rect": (524, 665, 107, 54),
         "phases": ["white"], "text": "Обложка обожжена.",
         "repeatable": True},

        {"id": "black_book", "name": "Чёрная книга", "rect": (663, 635, 102, 71),
         "phases": ["white"], "text": "Страницы пусты.",
         "repeatable": True},

        {"id": "note_under_book", "name": "Записка", "rect": (769, 653, 40, 49),
         "phases": ["white"], "text": "Клочок. Слова стёрты.",
         "repeatable": True},

        {"id": "note_right", "name": "Записка", "rect": (1063, 585, 79, 43),
         "phases": ["white"], "text": "Почерк неровный.",
         "repeatable": True},

        {"id": "note_left", "name": "Записка", "rect": (548, 547, 77, 27),
         "phases": ["white"], "text": "Бумага влажная.",
         "repeatable": True},

        {"id": "scratches", "name": "Царапины", "rect": (924, 123, 218, 250),
         "phases": ["red"], "dialogue": "red_voice",
         "hidden_if": "night1_red_taken"},

        {"id": "note", "name": "Записка", "rect": (502, 530, 29, 33),
         "phases": ["black"], "note_clicks": True,
         "hidden_if": "night1_note_gone"},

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
            "phases": ["white"], "text": "Смятая. Пахнет железом.",
            "repeatable": True,
        },
    ],

    "dialogues": {
        "cup_choice": {
            "nodes": [
                {"text": "Выпей. Это поможет.", "speaker": "white",
                 "choices": [
                     {"color": "white", "text": "Выпить",
                      "actions": ["flag:whiteTrust+1"], "next": 1},
                     {"color": "red", "text": "Вылить",
                      "actions": ["flag:redTrust+1"], "next": 1},
                     {"color": "black", "text": "Оставить",
                      "actions": ["flag:blackTruth+1"], "next": 1},
                 ]},
                {"text": "Чашка исчезает.", "end": True,
                 "exit_actions": [
                     "flag:night1_cup_taken",
                     "add_fragment:cup:Чашка",
                     "start_dialogue:white_offer",
                 ]},
            ],
        },
        "white_offer": {
            "nodes": [
                {"text": "Я могу забрать одно воспоминание.", "speaker": "white",
                 "choices": [
                     {"color": "white", "text": "Сотри.",
                      "actions": ["queue_erase"], "next": 1},
                     {"color": "red", "text": "Не смей.",
                      "actions": ["flag:whiteMuted"], "next": 2},
                     {"color": "black", "text": "Зачем тебе это?",
                      "actions": ["flag:whiteMuted"], "next": 2},
                 ]},
                {"text": "Я забираю часть тебя.", "end": True,
                 "exit_actions": ["flag:night1_white_done"]},
                {"text": "Хорошо. Я подожду.", "end": True,
                 "exit_actions": ["flag:night1_white_done"]},
            ],
        },
        "red_voice": {
            "nodes": [
                {"text": "Это ты. Ты пыталась выцарапать дверь.",
                 "end": False, "next": 1},
                {"text": "Они держат тебя здесь. Беги.", "speaker": "red",
                 "end": True,
                 "exit_actions": [
                     "flag:night1_red_done", "flag:night1_red_taken",
                     "add_fragment:scratches:Царапины",
                 ]},
            ],
        },
    },

    "dream": {
        "screens": [
            {"text": "Белый коридор. Дверь в конце."},
            {"text": "Ты идёшь к ней.", "choice": "Идти"},
            {"text": "Дверь отодвигается на шаг."},
            {"text": "Свет гаснет."},
        ],
    },
}