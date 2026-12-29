import sys
import os

PALATA_MVP_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(PALATA_MVP_DIR)
for import_dir in (PROJECT_ROOT, PALATA_MVP_DIR):
    if import_dir not in sys.path:
        sys.path.insert(0, import_dir)

# Windows DPI awareness — чтобы NOFRAME/FULLSCREEN совпадали с реальным разрешением
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass

import pygame
import random
import time
import config
import assets
import save as save_mod
import audio
import blink
import memory
import dialogue
import room as room_mod
import nights

from systems.game_flow import GameFlowMixin
from ui.menu_controller import MenuControllerMixin
from ui.renderer import RendererMixin
from phone.phone_ui import PhoneUI
from phone.phone import Phone


class Game(GameFlowMixin, MenuControllerMixin, RendererMixin):
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Between Blinks")

        self.info = pygame.display.Info()
        self.screen_mode = 0
        self.apply_screen_mode()

        self.canvas = pygame.Surface((config.SCREEN_W, config.SCREEN_H))
        self.phone_ui = PhoneUI(self.canvas)
        self.phone = Phone()
        self.clock = pygame.time.Clock()
        self.running = True

        audio.init()

        self.save_data = save_mod.load(0)
        self.flags = dict(self.save_data.get("flags", {}))
        self.seen = dict(self.save_data.get("seen_items", {}))
        self.settings = dict(self.save_data.get("settings", {}))
        self.text_speed = self.settings.get("text_speed", "medium")
        self.debug = bool(self.settings.get("debug", False))

        self.screen_mode = self.settings.get("screen_mode", 0)
        self.apply_screen_mode()

        base_dir = os.path.dirname(os.path.abspath(__file__))
        bg_path = os.path.join(base_dir, "..", "assets", "art_back", "menu_bg.png")
        try:
            self.menu_bg = pygame.image.load(bg_path).convert()
            self.menu_bg = pygame.transform.scale(
                self.menu_bg, (config.SCREEN_W, config.SCREEN_H)
            )
        except Exception:
            self.menu_bg = pygame.Surface((config.SCREEN_W, config.SCREEN_H))
            self.menu_bg.fill((5, 5, 5))

        self.state = "SPLASH"
        self.state_before_pause = "MENU"
        self.settings_return_state = "MENU"
        self.splash_timer = 0.0

        self.night_id = None
        self.night_data = None
        self.stage_idx = 0
        self.blink_timer = blink.BlinkTimer()
        self.blink_count = 0
        self.dialog = dialogue.DialogueView()
        self.mem = memory.MemoryStack(5)

        self.state_before_dialogue = "MENU"
        self.state_before_memory = "MENU"
        self._pending_dialogue = None
        self._pending_erase = False
        self._memory_ctx = None
        self._item_anim = {}
        self._memory_card_rects = []

        self.hover_item = None
        self.t = 0.0
        self.notice = None
        self.notice_until = 0.0
        self.dream_screens = []
        self.dream_idx = 0
        self.intro_screens = []
        self.intro_idx = 0

        self.fake_btn_timer = 0.0
        self.fake_btn_text = "???"
        self.fake_btn_color = (5, 5, 5)

        self.calibrating = False
        self.calib_start = None
        self.calib_end = None

    def _get_desktop_size(self):
        try:
            sizes = pygame.display.get_desktop_sizes()
            if sizes:
                w, h = sizes[0]
                if w > 0 and h > 0:
                    return w, h
        except Exception:
            pass
        try:
            inf = pygame.display.Info()
            w, h = inf.current_w, inf.current_h
            if w > 0 and h > 0:
                return w, h
        except Exception:
            pass
        return config.SCREEN_W, config.SCREEN_H

    def apply_screen_mode(self):
        desk_w, desk_h = self._get_desktop_size()
        try:
            if self.screen_mode == 0:
                # Оконный: RESIZABLE -> работают кнопки свернуть/развернуть/изменить размер
                self.screen = pygame.display.set_mode(
                    (config.SCREEN_W, config.SCREEN_H), pygame.RESIZABLE
                )
            elif self.screen_mode == 1:
                # Полноэкранный (F11)
                self.screen = pygame.display.set_mode(
                    (desk_w, desk_h), pygame.FULLSCREEN
                )
            elif self.screen_mode == 2:
                # Без рамок на весь экран
                os.environ["SDL_VIDEO_WINDOW_POS"] = "0,0"
                self.screen = pygame.display.set_mode(
                    (desk_w, desk_h), pygame.NOFRAME
                )
        except pygame.error as e:
            print(f"Ошибка видеодрайвера: {e}. Откат в оконный режим.")
            self.screen_mode = 0
            self.screen = pygame.display.set_mode(
                (config.SCREEN_W, config.SCREEN_H), pygame.RESIZABLE
            )
        self._recalc_scale()

    def _recalc_scale(self):
        w, h = self.screen.get_size()
        if w <= 0 or h <= 0:
            w, h = config.SCREEN_W, config.SCREEN_H
        self.scale = min(w / config.SCREEN_W, h / config.SCREEN_H)
        self.offset_x = (w - int(config.SCREEN_W * self.scale)) // 2
        self.offset_y = (h - int(config.SCREEN_H * self.scale)) // 2

    def persist(self, slot=0):
        completed = list(set(self.save_data.get("completed_nights", [])))
        current = self.night_id or self.save_data.get("current_night")
        self.save_data = {
            "version": config.VERSION,
            "current_night": current,
            "completed_nights": completed,
            "flags": dict(self.flags),
            "memory_stack": self.mem.to_save(),
            "seen_items": dict(self.seen),
            "settings": {
                "text_speed": self.text_speed,
                "debug": self.debug,
                "screen_mode": self.screen_mode,
            },
            "prologue_done": bool(self.flags.get("prologue_done")),
        }
        save_mod.save(self.save_data, slot)

    def quit_game(self):
        if self.state not in (
            "MENU", "SPLASH", "SETTINGS", "PAUSE",
            "SAVE_MENU", "LOAD_MENU",
        ):
            self.persist(0)
        self.running = False

    def _reset_all(self):
        save_mod.reset(0)
        self.save_data = save_mod.load(0)
        self.flags = {}
        self.seen = {}
        self.mem.clear()
        self.night_id = None
        self.night_data = None

    def start_night(self, night_id, slot=0):
        loaded_data = save_mod.load(slot)
        self.save_data = loaded_data
        self.flags = dict(loaded_data.get("flags", {}))
        self.seen = dict(loaded_data.get("seen_items", {}))
        self.mem.from_save(loaded_data.get("memory_stack", []))

        data = nights.get_night(night_id)
        if data is None:
            self.show_notice(f"Ночь '{night_id}' не найдена")
            self.state = "MENU"
            return

        self.night_id = night_id
        self.night_data = data
        self.stage_idx = 0
        self.blink_timer = blink.BlinkTimer()
        self.blink_count = 0
        self._item_anim = {}
        self.dialog.reset()
        self.calibrating = False
        self.calib_start = None
        self.calib_end = None

        intro = data.get("intro_screens", [])
        if intro:
            self.intro_screens = list(intro)
            self.intro_idx = 0
            self.state = "INTRO"
        else:
            self.intro_screens = []
            self.intro_idx = 0
            self.state = "ROOM"
            self._enter_stage(0)

    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.quit_game()
                return
            if e.type == pygame.VIDEORESIZE:
                if self.screen_mode == 0 and e.w > 0 and e.h > 0:
                    self.screen = pygame.display.set_mode(
                        (e.w, e.h), pygame.RESIZABLE
                    )
                    self._recalc_scale()
                continue
            if e.type == pygame.KEYDOWN:
                self._handle_key(e)
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                self._handle_click(e.pos)

    def _handle_key(self, e):
        # F11 работает в любом состоянии: окно <-> полный экран
        if e.key == pygame.K_F11:
            if self.screen_mode == 1:
                self.screen_mode = 0
            else:
                self.screen_mode = 1
            self.settings["screen_mode"] = self.screen_mode
            self.apply_screen_mode()
            self.persist(0)
            return

        if self.state == "SPLASH":
            self.state = "MENU"
            return

        if e.key == pygame.K_ESCAPE:
            if self.state == "SETTINGS":
                self.state = self.settings_return_state
            elif self.state in ("SAVE_MENU", "LOAD_MENU"):
                self.state = (
                    "PAUSE" if self.state_before_pause == "PAUSE" else "MENU"
                )
            elif self.state in ("ROOM", "DIALOGUE"):
                self.state_before_pause = self.state
                self.state = "PAUSE"
            elif self.state == "PAUSE":
                self.state = self.state_before_pause
            else:
                self.quit_game()
            return

        if self.phone.handle_event(e, can_toggle=self.state in ("ROOM", "DIALOGUE")):
            return

        if e.key == pygame.K_c and self.state == "ROOM":
            self.calibrating = not self.calibrating
            self.calib_start = None
            self.calib_end = None
            return

    def _handle_click(self, pos):
        if self.state == "SPLASH":
            self.state = "MENU"
        elif self.state == "MENU":
            self._handle_menu_click(pos)
        elif self.state == "SETTINGS":
            self._handle_settings_click(pos)
        elif self.state == "PAUSE":
            self._handle_pause_click(pos)
        elif self.state == "SAVE_MENU":
            self._handle_save_click(pos)
        elif self.state == "LOAD_MENU":
            self._handle_load_click(pos)
        elif self.state == "INTRO":
            self._handle_intro_click(pos)
        elif self.state == "ROOM":
            self._handle_room_click(pos)
        elif self.state == "DIALOGUE":
            self._handle_dialogue_click(pos)
        elif self.state == "MEMORY":
            self._handle_memory_click(pos)
        elif self.state == "SLEEP":
            self._handle_sleep_click(pos)
        elif self.state == "END":
            self.state = "MENU"

    def show_notice(self, text):
        self.notice = text
        self.notice_until = self.t + 2.5

    def update(self, dt):
        self.t += dt
        speed = config.TEXT_SPEEDS.get(self.text_speed, 55.0)

        if self.state == "SPLASH":
            self.splash_timer += dt
            if self.splash_timer > 3.0:
                self.state = "MENU"

        if self.state not in (
            "PAUSE", "SAVE_MENU", "LOAD_MENU",
            "SETTINGS", "MENU", "SPLASH",
        ):
            if self.state == "DIALOGUE":
                self.dialog.update(dt, speed)

            if self.state == "ROOM" and self.night_data:
                stage = self.current_stage()
                adv = stage.get("advance_flag")
                end_flag = stage.get("end_flag")
                can_blink = bool(adv and self.flags.get(adv))
                if self.blink_timer.update(dt) and can_blink:
                    self.blink_count += 1
                    self._advance_stage()
                if end_flag and self.flags.get(end_flag):
                    self.enter_sleep()

                mx, my = pygame.mouse.get_pos()
                mx_c = int((mx - self.offset_x) / self.scale)
                my_c = int((my - self.offset_y) / self.scale)
                self.hover_item = room_mod.find_hover(
                    self.night_data.get("items", []),
                    (mx_c, my_c),
                    self.current_phase(),
                    self.flags,
                )
            else:
                self.hover_item = None

            for iid, anim in self._item_anim.items():
                if "pulse_start" in anim:
                    elapsed = self.t - anim["pulse_start"]
                    total = 0.6
                    if elapsed < total:
                        p = elapsed / total
                        import math
                        anim["pulse"] = 1.0 + 0.1 * abs(
                            math.sin(p * 2 * 3.14159 * 2)
                        )
                    else:
                        anim["pulse"] = 1.0
                        anim.pop("pulse_start", None)
        else:
            self.hover_item = None

        self.fake_btn_timer += dt
        if self.fake_btn_timer > 0.15:
            self.fake_btn_timer = 0
            chars = "#@$%&?!*"
            self.fake_btn_text = "".join(random.choice(chars) for _ in range(3))
            self.fake_btn_color = random.choice([
                (242, 240, 234), (196, 0, 24), (5, 5, 5)
            ])

        if self.notice and self.t >= self.notice_until:
            self.notice = None

    def run(self):
        while self.running:
            dt = self.clock.tick(config.FPS) / 1000.0
            if dt > 0.1:
                dt = 0.1
            self.handle_events()
            if not self.running:
                break
            self.update(dt)
            self.draw()
        pygame.quit()


if __name__ == "__main__":
    try:
        Game().run()
    except Exception as e:
        print("Fatal error:", e)
        import traceback
        traceback.print_exc()
        pygame.quit()
        sys.exit(1)