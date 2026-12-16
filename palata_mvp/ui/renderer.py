from __future__ import annotations

import time
import pygame
import config
import assets
import save as save_mod

import room as room_mod
import pygame
import config
import assets


class RendererMixin:
    """Отрисовка всех экранов игры."""

    def draw(self):
            self.canvas.fill((5, 5, 5))

            if self.state == "SPLASH":
                self._draw_splash()
            elif self.state == "MENU":
                self._draw_menu()
            elif self.state == "SETTINGS":
                self._draw_settings()
            elif self.state == "PAUSE":
                self._draw_pause()
            elif self.state == "SAVE_MENU":
                self._draw_slots_menu("СОХРАНЕНИЕ")
            elif self.state == "LOAD_MENU":
                self._draw_slots_menu("ЗАГРУЗКА")
            elif self.state == "INTRO":
                self._draw_intro()
            elif self.state in ("ROOM", "DIALOGUE", "MEMORY"):
                self._draw_room_scene()
                if self.state == "DIALOGUE":
                    self.dialog.draw(self.canvas)
                elif self.state == "MEMORY":
                    self._draw_memory_menu()
                self._draw_hud()
                if self.phone_open:
                    self._draw_phone()

            elif self.state == "SLEEP":
                self._draw_sleep()
            elif self.state == "END":
                self._draw_end()

            if self.notice:
                self._draw_notice()

            scaled = pygame.transform.scale(
                self.canvas,
                (int(config.SCREEN_W * self.scale),
                 int(config.SCREEN_H * self.scale))
            )
            self.screen.fill((0, 0, 0))
            self.screen.blit(scaled, (self.offset_x, self.offset_y))
            pygame.display.flip()
    def _draw_phone(self):
        if not self.phone_open:
            return

        phone_rect = pygame.Rect(
            config.SCREEN_W - 180,
            100,
            160,
            300
        )

        pygame.draw.rect(self.canvas, (20, 20, 20), phone_rect)
        pygame.draw.rect(self.canvas, (196, 0, 24), phone_rect, 3)
    def _draw_splash(self):
            self.canvas.blit(self.menu_bg, (0, 0))
            overlay = pygame.Surface(
                (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 100))
            self.canvas.blit(overlay, (0, 0))
            title = "BETWEEN BLINKS"
            tw, th = assets.text_size(title)
            assets.draw_text(
                self.canvas, title,
                ((config.SCREEN_W - tw) // 2 + 3, 300 + 3), (0, 0, 0)
            )
            assets.draw_text(
                self.canvas, title,
                ((config.SCREEN_W - tw) // 2, 300), (196, 0, 24)
            )

    def _draw_menu(self):
            self.canvas.blit(self.menu_bg, (0, 0))
            LIGHT_RED = (220, 30, 40)
            title = "BETWEEN BLINKS"
            tw, th = assets.text_size(title)
            assets.draw_text(
                self.canvas, title,
                ((config.SCREEN_W - tw) // 2 + 2, 70 + 2), (0, 0, 0)
            )
            assets.draw_text(
                self.canvas, title,
                ((config.SCREEN_W - tw) // 2, 70), LIGHT_RED
            )

            mx, my = pygame.mouse.get_pos()
            mx_c = int((mx - self.offset_x) / self.scale)
            my_c = int((my - self.offset_y) / self.scale)

            for rect, kind, label in self._menu_buttons():
                hovered = rect.collidepoint((mx_c, my_c))
                btn_surf = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
                if hovered:
                    btn_surf.fill((196, 0, 24, 230))
                    fg = (5, 5, 5)
                    border = (255, 255, 255)
                else:
                    btn_surf.fill((5, 5, 5, 180))
                    fg = LIGHT_RED
                    border = LIGHT_RED

                if kind == "cont" and not save_mod.has_save(0):
                    if not hovered:
                        fg = (80, 30, 30)
                    label = "Нет сохранения"

                self.canvas.blit(btn_surf, (rect.x, rect.y))
                pygame.draw.rect(self.canvas, border, rect, 2)

                if kind == "fake":
                    text_to_draw = self.fake_btn_text
                    fg = self.fake_btn_color
                    if fg == (5, 5, 5) and hovered:
                        fg = LIGHT_RED
                else:
                    text_to_draw = label

                tw, th = assets.text_size(text_to_draw)
                tx = rect.x + (rect.w - tw) // 2
                ty = rect.y + (rect.h - th) // 2
                assets.draw_text(self.canvas, text_to_draw, (tx, ty), fg)

    def _draw_pause(self):
            self._draw_room_scene()
            overlay = pygame.Surface(
                (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
            )
            overlay.fill((5, 5, 5, 230))
            self.canvas.blit(overlay, (0, 0))

            title = "ПАУЗА"
            tw, th = assets.text_size(title)
            assets.draw_text(
                self.canvas, title,
                (config.SCREEN_W // 2 - tw // 2, 80), (196, 0, 24)
            )

            mx, my = pygame.mouse.get_pos()
            mx_c = int((mx - self.offset_x) / self.scale)
            my_c = int((my - self.offset_y) / self.scale)

            for rect, kind, label in self._pause_buttons():
                hovered = rect.collidepoint((mx_c, my_c))
                bg = (14, 10, 11) if hovered else (5, 5, 5)
                fg = (196, 0, 24) if hovered else (242, 240, 234)
                border = (196, 0, 24) if hovered else (14, 10, 11)
                pygame.draw.rect(self.canvas, bg, rect)
                pygame.draw.rect(self.canvas, border, rect, 2)
                tw, th = assets.text_size(label)
                assets.draw_text(
                    self.canvas, label,
                    (rect.x + (rect.w - tw) // 2, rect.y + (rect.h - th) // 2),
                    fg
                )

    def _draw_slots_menu(self, title):
            self._draw_room_scene()
            overlay = pygame.Surface(
                (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
            )
            overlay.fill((5, 5, 5, 230))
            self.canvas.blit(overlay, (0, 0))

            tw, th = assets.text_size(title)
            assets.draw_text(
                self.canvas, title,
                (config.SCREEN_W // 2 - tw // 2, 80), (196, 0, 24)
            )

            mx, my = pygame.mouse.get_pos()
            mx_c = int((mx - self.offset_x) / self.scale)
            my_c = int((my - self.offset_y) / self.scale)

            for rect, slot, label in self._slot_buttons():
                hovered = rect.collidepoint((mx_c, my_c))
                info = save_mod.get_save_info(slot) if slot >= 0 else None
                bg = (14, 10, 11) if hovered else (5, 5, 5)
                border = (196, 0, 24) if hovered else (14, 10, 11)
                pygame.draw.rect(self.canvas, bg, rect)
                pygame.draw.rect(self.canvas, border, rect, 2)
                assets.draw_text(
                    self.canvas, label,
                    (rect.x + 15, rect.y + 10),
                    (196, 0, 24) if hovered else (242, 240, 234)
                )
                if slot == -1:
                    pass
                elif info:
                    nt = info["night"]
                    if nt == "prologue":
                        nt = "Пролог"
                    elif nt == "corridor":
                        nt = "Коридор"
                    elif nt == "bathroom":
                        nt = "Ванная"
                    elif nt == "night1":
                        nt = "Ночь 1"
                    time_str = time.strftime(
                        "%d.%m.%Y %H:%M", time.localtime(info["time"])
                    )
                    assets.draw_text(
                        self.canvas,
                        f"Ночь: {nt} | {time_str}",
                        (rect.x + 15, rect.y + 35),
                        (150, 150, 150)
                    )
                else:
                    assets.draw_text(
                        self.canvas, "— Пусто —",
                        (rect.x + 15, rect.y + 35), (80, 80, 80)
                    )

    def _draw_settings(self):
            if self.state_before_pause == "PAUSE":
                self._draw_room_scene()
                overlay = pygame.Surface(
                    (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
                )
                overlay.fill((5, 5, 5, 230))
                self.canvas.blit(overlay, (0, 0))
            else:
                self.canvas.blit(self.menu_bg, (0, 0))
                overlay = pygame.Surface(
                    (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
                )
                overlay.fill((0, 0, 0, 200))
                self.canvas.blit(overlay, (0, 0))

            title = "НАСТРОЙКИ"
            tw, th = assets.text_size(title)
            assets.draw_text(
                self.canvas, title,
                (config.SCREEN_W // 2 - tw // 2, 50), (196, 0, 24)
            )

            mx, my = pygame.mouse.get_pos()
            mx_c = int((mx - self.offset_x) / self.scale)
            my_c = int((my - self.offset_y) / self.scale)

            for rect, kind, key, label in self._settings_buttons():
                active = (
                    (kind == "speed" and key == self.text_speed)
                    or (kind == "debug" and self.debug)
                )
                hovered = rect.collidepoint((mx_c, my_c))
                bg = (196, 0, 24) if active else (
                    (14, 10, 11) if hovered else (5, 5, 5)
                )
                fg = (5, 5, 5) if active else (242, 240, 234)
                border = (196, 0, 24) if (active or hovered) else (14, 10, 11)

                if kind == "screen":
                    bg = (14, 10, 11) if hovered else (5, 5, 5)
                    fg = (242, 240, 234)
                    mode_str = ["Оконный", "Полный экран", "Без рамок"][self.screen_mode]
                    label = f"Экран: {mode_str}"
                elif kind == "debug":
                    label = f"Debug: {'ВКЛ' if self.debug else 'ВЫКЛ'}"

                pygame.draw.rect(self.canvas, bg, rect)
                pygame.draw.rect(self.canvas, border, rect, 2)
                tw, th = assets.text_size(label)
                assets.draw_text(
                    self.canvas, label,
                    (rect.x + (rect.w - tw) // 2, rect.y + (rect.h - th) // 2),
                    fg
                )

            hint = "Нажми ESC для возврата"
            tw, th = assets.text_size(hint)
            assets.draw_text(
                self.canvas, hint,
                (config.SCREEN_W // 2 - tw // 2, config.SCREEN_H - 40),
                (242, 240, 234)
            )

    def _draw_room_scene(self):
            if not self.night_data:
                return
            bg = self.night_data.get("bg", "room.png")
            room_mod.draw_room(
                self.canvas, self.current_phase(), self.t,
                self.night_data.get("items", []),
                self.hover_item, self.seen, self.flags,
                self._item_anim, bg,
            )

            if self.calibrating:
                mx, my = pygame.mouse.get_pos()
                mx_c = int((mx - self.offset_x) / self.scale)
                my_c = int((my - self.offset_y) / self.scale)
                if self.calib_start:
                    pygame.draw.circle(self.canvas, (0, 255, 0), self.calib_start, 5)
                    rect = pygame.Rect(
                        min(self.calib_start[0], mx_c),
                        min(self.calib_start[1], my_c),
                        abs(mx_c - self.calib_start[0]),
                        abs(my_c - self.calib_start[1])
                    )
                    pygame.draw.rect(self.canvas, (0, 255, 0), rect, 2)
                hint = "РЕЖИМ КАЛИБРОВКИ: Кликни по углам (C — выйти)"
                tw, th = assets.text_size(hint)
                pygame.draw.rect(
                    self.canvas, (0, 0, 0),
                    (config.SCREEN_W // 2 - tw // 2 - 10, 20, tw + 20, th + 10)
                )
                assets.draw_text(
                    self.canvas, hint,
                    (config.SCREEN_W // 2 - tw // 2, 25), (0, 255, 0)
                )

    def _draw_hud(self):
            if not self.night_data:
                return
            if self.debug:
                info = (
                    f"[DEBUG] phase={self.current_phase()} "
                    f"stage={self.stage_idx} state={self.state}"
                )
                assets.draw_text(
                    self.canvas, info,
                    (20, config.SCREEN_H - 30), (196, 0, 24)
                )
                mx, my = pygame.mouse.get_pos()
                mx_c = int((mx - self.offset_x) / self.scale)
                my_c = int((my - self.offset_y) / self.scale)
                assets.draw_text(
                    self.canvas, f"X: {mx_c}, Y: {my_c}",
                    (config.SCREEN_W - 150, 20), (0, 255, 0)
                )
                for item in self.night_data.get("items", []):
                    if "poly" in item:
                        pygame.draw.polygon(
                            self.canvas, (196, 0, 24), item["poly"], 1
                        )
                    else:
                        pygame.draw.rect(
                            self.canvas, (196, 0, 24), item["rect"], 1
                        )

    def _draw_memory_menu(self):
            overlay = pygame.Surface(
                (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
            )
            overlay.fill((5, 5, 5, 200))
            self.canvas.blit(overlay, (0, 0))

            title = "Память переполнена. Выбери, что выбросить."
            if self._memory_ctx and self._memory_ctx.get("kind") == "erase":
                title = "Что я заберу?"
            assets.draw_text(self.canvas, title, (40, 40), (242, 240, 234))

            self._memory_card_rects = []
            n = len(self.mem.items)
            if n == 0:
                assets.draw_text(
                    self.canvas, "(Пусто — клик для продолжения)",
                    (40, 80), (242, 240, 234)
                )
                return

            cw, ch, gap = 140, 100, 15
            total = n * cw + (n - 1) * gap
            start_x = (config.SCREEN_W - total) // 2
            y = 150
            mx, my = pygame.mouse.get_pos()
            mx_c = int((mx - self.offset_x) / self.scale)
            my_c = int((my - self.offset_y) / self.scale)
            for i, it in enumerate(self.mem.items):
                x = start_x + i * (cw + gap)
                rect = pygame.Rect(x, y, cw, ch)
                self._memory_card_rects.append(rect)
                hovered = rect.collidepoint((mx_c, my_c))
                pygame.draw.rect(self.canvas, (242, 240, 234), rect)
                pygame.draw.rect(
                    self.canvas, (196, 0, 24), rect, 3 if hovered else 1
                )
                lines = assets.wrap_text(it["display_name"], cw - 20)
                ty = y + 15
                for ln in lines[:4]:
                    assets.draw_text(
                        self.canvas, ln, (x + 10, ty), (5, 5, 5)
                    )
                    ty += 20

    def _draw_intro(self):
            self.canvas.fill((5, 5, 5))
            if self.intro_idx >= len(self.intro_screens):
                return
            scr = self.intro_screens[self.intro_idx]
            text = scr.get("text", "")
            lines = assets.wrap_text(text, config.SCREEN_W - 100)
            line_h = 24
            ty = (config.SCREEN_H - len(lines) * line_h) // 2
            for ln in lines:
                tw, th = assets.text_size(ln)
                assets.draw_text(
                    self.canvas, ln,
                    ((config.SCREEN_W - tw) // 2, ty), (242, 240, 234)
                )
                ty += line_h
            hint = "(клик)"
            tw, th = assets.text_size(hint)
            assets.draw_text(
                self.canvas, hint,
                ((config.SCREEN_W - tw) // 2, config.SCREEN_H - 50),
                (80, 80, 80)
            )

    def _draw_sleep(self):
            black = bool((self.night_data or {}).get("dream_black"))
            bg = (5, 5, 5) if black else (242, 240, 234)
            fg = (242, 240, 234) if black else (5, 5, 5)
            self.canvas.fill(bg)
            if self.dream_idx < len(self.dream_screens):
                scr = self.dream_screens[self.dream_idx]
                text = scr.get("text", "")
                lines = assets.wrap_text(text, config.SCREEN_W - 100)
                ty = (config.SCREEN_H - len(lines) * 24) // 2 - 20
                for ln in lines:
                    tw, th = assets.text_size(ln)
                    assets.draw_text(
                        self.canvas, ln,
                        ((config.SCREEN_W - tw) // 2, ty), fg
                    )
                    ty += 24
                choice = scr.get("choice")
                if choice:
                    bw, bh = 200, 40
                    rect = pygame.Rect(
                        (config.SCREEN_W - bw) // 2, ty + 30, bw, bh
                    )
                    pygame.draw.rect(self.canvas, bg, rect)
                    pygame.draw.rect(self.canvas, fg, rect, 2)
                    tw, th = assets.text_size(choice)
                    assets.draw_text(
                        self.canvas, choice,
                        (rect.x + (bw - tw) // 2, rect.y + (bh - th) // 2),
                        fg
                    )
                assets.draw_text(
                    self.canvas, "(клик)",
                    (20, config.SCREEN_H - 30), fg
                )

    def _draw_end(self):
            self.canvas.fill((5, 5, 5))
            text = "КОНЕЦ ДЕМО"
            tw, th = assets.text_size(text)
            assets.draw_text(
                self.canvas, text,
                ((config.SCREEN_W - tw) // 2, config.SCREEN_H // 2 - 10),
                (242, 240, 234)
            )
            hint = "(клик — в меню)"
            tw, th = assets.text_size(hint)
            assets.draw_text(
                self.canvas, hint,
                ((config.SCREEN_W - tw) // 2, config.SCREEN_H // 2 + 30),
                (242, 240, 234)
            )

    def _draw_notice(self):
            tw, th = assets.text_size(self.notice)
            box = pygame.Rect(
                (config.SCREEN_W - tw - 20) // 2,
                config.SCREEN_H - 80,
                tw + 20, th + 10
            )
            overlay = pygame.Surface((box.w, box.h), pygame.SRCALPHA)
            overlay.fill((5, 5, 5, 200))
            self.canvas.blit(overlay, box.topleft)
            pygame.draw.rect(self.canvas, (196, 0, 24), box, 2)
            assets.draw_text(
                self.canvas, self.notice,
                (box.x + 10, box.y + 5), (242, 240, 234)
            )
