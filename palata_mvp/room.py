import pygame
import config
import os

_bg_cache = {}


def get_bg(bg_name="room.png"):
    if bg_name in _bg_cache:
        return _bg_cache[bg_name]
    base_dir = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(base_dir, "..", "assets", "art_back", bg_name)
    try:
        img = pygame.image.load(img_path).convert()
        img = pygame.transform.scale(img, (config.SCREEN_W, config.SCREEN_H))
    except Exception:
        img = pygame.Surface((config.SCREEN_W, config.SCREEN_H))
        img.fill((30, 10, 10))
    _bg_cache[bg_name] = img
    return img


def point_in_poly(x, y, poly):
    n = len(poly)
    inside = False
    p1x, p1y = poly[0]
    for i in range(n + 1):
        p2x, p2y = poly[i % n]
        if y > min(p1y, p2y):
            if y <= max(p1y, p2y):
                if x <= max(p1x, p2x):
                    if p1y != p2y:
                        xints = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                        if p1x == p2x or x <= xints:
                            inside = not inside
        p1x, p1y = p2x, p2y
    return inside


def item_visible(item, phase, flags):
    if phase not in item.get("phases", ["white", "red", "black"]):
        return False
    if item.get("hidden_if") and flags.get(item["hidden_if"]):
        return False
    if item.get("visible_if") and not flags.get(item["visible_if"]):
        return False
    return True


def draw_room(screen, phase, t, items, hover_id, seen, flags, item_anim,
              bg_name="room.png"):
    screen.blit(get_bg(bg_name), (0, 0))
    if phase == "red":
        overlay = pygame.Surface(
            (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
        )
        overlay.fill((196, 0, 24, 60))
        screen.blit(overlay, (0, 0))
    elif phase == "black":
        overlay = pygame.Surface(
            (config.SCREEN_W, config.SCREEN_H), pygame.SRCALPHA
        )
        overlay.fill((5, 5, 5, 240))
        screen.blit(overlay, (0, 0))

    for item in items:
        if not item_visible(item, phase, flags):
            continue
        if "poly" in item:
            continue
        rect = pygame.Rect(item["rect"])
        if item["id"] == "red_spot" and "pulse" in item_anim.get("red_spot", {}):
            pulse = item_anim["red_spot"]["pulse"]
            nw, nh = int(rect.w * pulse), int(rect.h * pulse)
            nx, ny = rect.centerx - nw // 2, rect.centery - nh // 2
            pygame.draw.ellipse(screen, (196, 0, 24), (nx, ny, nw, nh), 3)


def find_hover(items, pos, phase, flags):
    mx, my = pos
    for item in items:
        if not item_visible(item, phase, flags):
            continue
        if "poly" in item:
            if point_in_poly(mx, my, item["poly"]):
                return item["id"]
        else:
            r = pygame.Rect(item["rect"])
            if r.collidepoint(pos):
                return item["id"]
    return None


def find_clicked(items, pos, phase, flags):
    mx, my = pos
    for item in items:
        if not item_visible(item, phase, flags):
            continue
        if "poly" in item:
            if point_in_poly(mx, my, item["poly"]):
                return item
        else:
            r = pygame.Rect(item["rect"])
            if r.collidepoint(pos):
                return item
    return None