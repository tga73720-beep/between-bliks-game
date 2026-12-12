import pygame
import config

_font = None

def get_font():
    global _font
    if _font is not None: return _font
    for name in ("couriernew", "consolas", "arial"):
        try:
            f = pygame.font.SysFont(name, 24)
            surf = f.render("Я", True, (255, 255, 255))
            if surf.get_width() >= 2:
                _font = f; return _font
        except Exception: continue
    _font = pygame.font.Font(None, 28); return _font

def draw_text(screen, text, pos, color):
    surf = get_font().render(text, True, color)
    screen.blit(surf, pos)
    return surf.get_size()

def text_size(text): return get_font().size(text)

def wrap_text(text, max_w):
    words = text.split(" "); lines, cur = [], ""
    for w in words:
        test = cur + (" " if cur else "") + w
        if text_size(test)[0] <= max_w: cur = test
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines or [""]