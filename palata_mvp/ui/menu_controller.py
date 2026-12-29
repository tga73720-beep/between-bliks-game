from __future__ import annotations

import pygame
import config
import save as save_mod
import nights


class MenuControllerMixin:
    """Обработчики и геометрия меню, слотов и настроек."""

    def _menu_buttons(self):
        cx = config.SCREEN_W // 2
        bw, bh, gap = 240, 45, 15
        start_y = 180
        return [
            (pygame.Rect(cx - bw // 2, start_y, bw, bh), "new", "Новая игра"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap), bw, bh),
             "cont", "Продолжить (Авто)"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 2, bw, bh),
             "load", "Загрузить"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 3, bw, bh),
             "settings", "Настройки"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 4, bw, bh),
             "fake", "???"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 5, bw, bh),
             "exit", "Выйти"),
        ]

    def _handle_menu_click(self, pos):
        mx = int((pos[0] - self.offset_x) / self.scale)
        my = int((pos[1] - self.offset_y) / self.scale)
        for rect, kind, label in self._menu_buttons():
            if not rect.collidepoint((mx, my)):
                continue
            if kind == "new":
                self._reset_all()
                self.start_night("prologue", 0)
            elif kind == "cont":
                if not save_mod.has_save(0):
                    self.show_notice("Нет сохранения")
                    return
                data = save_mod.load(0)
                night = data.get("current_night")
                if not night or night not in nights.NIGHTS:
                    self.show_notice("Сохранение устарело — начинаем заново")
                    self._reset_all()
                    self.start_night("prologue", 0)
                    return
                self.start_night(night, 0)
            elif kind == "load":
                self.state_before_pause = "MENU"
                self.state = "LOAD_MENU"
            elif kind == "settings":
                self.settings_return_state = "MENU"
                self.state = "SETTINGS"
            elif kind == "exit":
                self.quit_game()
            return

    def _pause_buttons(self):
        cx = config.SCREEN_W // 2
        bw, bh, gap = 200, 40, 15
        start_y = 160
        return [
            (pygame.Rect(cx - bw // 2, start_y, bw, bh), "resume", "Продолжить"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap), bw, bh),
             "save", "Сохранить"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 2, bw, bh),
             "load", "Загрузить"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 3, bw, bh),
             "settings", "Настройки"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 4, bw, bh),
             "tomenu", "В главное меню"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 5, bw, bh),
             "exit", "Выйти из игры"),
        ]

    def _handle_pause_click(self, pos):
        mx = int((pos[0] - self.offset_x) / self.scale)
        my = int((pos[1] - self.offset_y) / self.scale)
        for rect, kind, label in self._pause_buttons():
            if not rect.collidepoint((mx, my)):
                continue
            if kind == "resume":
                self.state = self.state_before_pause
            elif kind == "save":
                self.state_before_pause = "PAUSE"
                self.state = "SAVE_MENU"
            elif kind == "load":
                self.state_before_pause = "PAUSE"
                self.state = "LOAD_MENU"
            elif kind == "settings":
                self.settings_return_state = "PAUSE"
                self.state = "SETTINGS"
            elif kind == "tomenu":
                self.persist(0)
                self.state = "MENU"
                self.night_data = None
            elif kind == "exit":
                self.quit_game()
            return

    def _slot_buttons(self):
        cx = config.SCREEN_W // 2
        bw, bh, gap = 400, 60, 15
        start_y = 140
        return [
            (pygame.Rect(cx - bw // 2, start_y, bw, bh), 0, "Автосохранение"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap), bw, bh),
             1, "Слот 1"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 2, bw, bh),
             2, "Слот 2"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 3, bw, bh),
             3, "Слот 3"),
            (pygame.Rect(cx - bw // 2, start_y + (bh + gap) * 4, bw, bh),
             -1, "Назад"),
        ]

    def _handle_save_click(self, pos):
        mx = int((pos[0] - self.offset_x) / self.scale)
        my = int((pos[1] - self.offset_y) / self.scale)
        for rect, slot, label in self._slot_buttons():
            if not rect.collidepoint((mx, my)):
                continue
            if slot == -1:
                self.state = "PAUSE"
            elif slot == 0:
                self.show_notice("Автосохранение нельзя перезаписать вручную")
            else:
                self.persist(slot)
                self.show_notice(f"Сохранено в {label}")
                self.state = "PAUSE"
            return

    def _handle_load_click(self, pos):
        mx = int((pos[0] - self.offset_x) / self.scale)
        my = int((pos[1] - self.offset_y) / self.scale)
        for rect, slot, label in self._slot_buttons():
            if not rect.collidepoint((mx, my)):
                continue
            if slot == -1:
                self.state = (
                    "PAUSE" if self.state_before_pause == "PAUSE" else "MENU"
                )
            elif save_mod.has_save(slot):
                data = save_mod.load(slot)
                night = data.get("current_night")
                if night and night in nights.NIGHTS:
                    self.start_night(night, slot)
                else:
                    self.show_notice("Сохранение неполное")
            else:
                self.show_notice("Слот пуст")
            return

    def _settings_buttons(self):
        out = []
        y = 180
        # Скорость текста — ширина 150, чтобы текст не налезал
        for i, key in enumerate(("slow", "medium", "fast")):
            rect = pygame.Rect(180 + i * 160, y, 150, 28)
            label = {"slow": "Медленно", "medium": "Средне", "fast": "Быстро"}[key]
            out.append((rect, "speed", key, label))

        # Режим экрана — три кнопки по 180px
        out.append((pygame.Rect(180, 240, 180, 28), "screen", 0, "Оконный"))
        out.append((pygame.Rect(370, 240, 180, 28), "screen", 1, "Полный экран"))
        out.append((pygame.Rect(560, 240, 180, 28), "screen", 2, "Без рамок"))

        out.append((pygame.Rect(180, 310, 280, 28), "debug", None, "Debug"))
        out.append((pygame.Rect(180, 360, 280, 28), "reset", None, "Сброс автосейва"))
        out.append((pygame.Rect(180, 440, 280, 28), "back", None, "Назад"))
        return out

    def _handle_settings_click(self, pos):
        mx = int((pos[0] - self.offset_x) / self.scale)
        my = int((pos[1] - self.offset_y) / self.scale)
        for rect, kind, key, label in self._settings_buttons():
            if not rect.collidepoint((mx, my)):
                continue
            if kind == "speed":
                self.text_speed = key
                self.settings["text_speed"] = key
                self.persist(0)
            elif kind == "screen":
                self.screen_mode = key
                self.settings["screen_mode"] = key
                self.apply_screen_mode()
                self.persist(0)
            elif kind == "debug":
                self.debug = not self.debug
                self.settings["debug"] = self.debug
                self.persist(0)
            elif kind == "reset":
                self._reset_all()
                self.show_notice("Автосохранение полностью сброшено")
            elif kind == "back":
                self.state = self.settings_return_state
            return

    def _handle_memory_click(self, pos):
        mx = int((pos[0] - self.offset_x) / self.scale)
        my = int((pos[1] - self.offset_y) / self.scale)
        rects = getattr(self, "_memory_card_rects", [])
        if not rects:
            self._memory_ctx = None
            self.state = self.state_before_memory
            return
        for i, r in enumerate(rects):
            if r.collidepoint((mx, my)):
                self._resolve_memory(i)
                return