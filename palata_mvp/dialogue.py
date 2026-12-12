"""UI диалогового окна и кнопок выбора голоса."""
import pygame
import random
import config
import assets


GLITCH_CHARS = "!@#$%^&*?<>[]{}=+-_/\\|~"


class DialogueView:
    def __init__(self):
        self.reset()

    def reset(self):
        self.active = False
        self.text = ""
        self.speaker = None
        self.choices = []
        self.typed = 0.0
        self.typing = False
        self._choice_rects = []
        self._hover_idx = -1
        self._glitch_base = None
        self._glitch_timer = 0.0

    def _resolve_glitch(self):
        n = random.randint(5, 7)
        chunk = "".join(random.choice(GLITCH_CHARS) for _ in range(n))
        return self._glitch_base.replace("{glitch}", chunk)

    def start_text(self, text, speaker=None):
        self.active = True
        self.speaker = speaker
        self.choices = []
        self._choice_rects = []
        self._hover_idx = -1
        self._glitch_base = None
        self._glitch_timer = 0.0

        if text and "{glitch}" in text:
            self._glitch_base = text
            self.text = self._resolve_glitch()
            self.typed = float(len(self.text))
            self.typing = False
        else:
            self.text = text or ""
            self.typed = 0.0
            self.typing = bool(self.text)

    def start_choices(self, text, speaker, choices):
        self.active = True
        self.speaker = speaker
        self.choices = list(choices)
        self._choice_rects = []
        self._hover_idx = -1
        self._glitch_base = None
        self._glitch_timer = 0.0

        if text and "{glitch}" in text:
            self._glitch_base = text
            self.text = self._resolve_glitch()
        else:
            self.text = text or ""
        self.typed = float(len(self.text))
        self.typing = False

    def update(self, dt, speed):
        if self._glitch_base:
            self._glitch_timer += dt
            if self._glitch_timer >= 0.12:
                self._glitch_timer = 0.0
                self.text = self._resolve_glitch()
                self.typed = float(len(self.text))
        if not self.typing:
            return
        self.typed += speed * dt
        if self.typed >= len(self.text):
            self.typed = len(self.text)
            self.typing = False

    def skip_typing(self):
        if self.typing:
            self.typed = len(self.text)
            self.typing = False

    def is_done_typing(self):
        return not self.typing

    def handle_click(self, pos):
        if not self.active:
            return None
        if self.typing:
            self.skip_typing()
            return None
        if self.choices:
            for i, r in enumerate(self._choice_rects):
                if r.collidepoint(pos):
                    return i
            return None
        return -1

    def draw(self, screen):
        if not self.active:
            return
        h = config.DIALOG_H
        y = config.SCREEN_H - h
        box = pygame.Surface((config.SCREEN_W, h), pygame.SRCALPHA)
        box.fill((0, 0, 0, config.DIALOG_ALPHA))
        screen.blit(box, (0, y))
        pygame.draw.rect(screen, config.WHITE, (0, y, config.SCREEN_W, h), 1)

        shown = self.text[:int(self.typed)]
        lines = assets.wrap_text(shown, config.SCREEN_W - 2 * config.DIALOG_MARGIN)
        ty = y + config.DIALOG_MARGIN
        for line in lines:
            assets.draw_text(screen, line, (config.DIALOG_MARGIN, ty), config.WHITE)
            ty += 18

        if self.choices and not self.typing:
            self._draw_choices(screen, y)

    def _draw_choices(self, screen, box_y):
        n = len(self.choices)
        if n == 0:
            return
        bw = (config.SCREEN_W - 20 * (n + 1)) // n
        bh = 24
        by = box_y - bh - 8
        mx, my = pygame.mouse.get_pos()
        self._hover_idx = -1
        self._choice_rects = []
        for i, ch in enumerate(self.choices):
            bx = 20 + i * (bw + 20)
            rect = pygame.Rect(bx, by, bw, bh)
            self._choice_rects.append(rect)
            hovered = rect.collidepoint(mx, my)
            if hovered:
                self._hover_idx = i
            if ch["color"] == "white":
                bg, fg, border = config.BLACK, config.WHITE, config.WHITE
            elif ch["color"] == "red":
                bg, fg, border = config.BLACK, config.RED, config.RED
            else:
                bg, fg, border = config.WHITE, config.BLACK, config.BLACK
            bw_line = 2 if hovered else 1
            pygame.draw.rect(screen, bg, rect)
            pygame.draw.rect(screen, border, rect, bw_line)
            tw, th = assets.text_size(ch["text"])
            tx = bx + (bw - tw) // 2
            ty = by + (bh - th) // 2
            assets.draw_text(screen, ch["text"], (tx, ty), fg)