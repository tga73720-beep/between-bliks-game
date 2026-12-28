from __future__ import annotations

import os
import pygame


class PhoneScreen:
    """Screen bounds and compositing for the phone's inset display."""

    # Traced from the dark red inner bezel in Sprite-body.png (160x300).
    # The content extends beneath the bezel; PhoneUI draws the body last.
    SCREEN_POINTS = (
        (19, 36),
        (139, 36),
        (142, 39),
        (142, 258),
        (139, 261),
        (19, 261),
        (16, 258),
        (16, 39),
    )
    SCREEN_RECT = pygame.Rect(16, 36, 127, 226)

    def __init__(self, wallpaper: pygame.Surface | None = None):
        self.wallpaper: pygame.Surface | None = None
        self.mask = pygame.Surface(self.SCREEN_RECT.size, pygame.SRCALPHA)
        local_points = [
            (x - self.SCREEN_RECT.x, y - self.SCREEN_RECT.y)
            for x, y in self.SCREEN_POINTS
        ]
        pygame.draw.polygon(self.mask, (255, 255, 255, 255), local_points)
        if wallpaper is not None:
            self.set_wallpaper(wallpaper)

    @property
    def size(self) -> tuple[int, int]:
        return self.SCREEN_RECT.size

    def get_rect(self, phone_position: tuple[int, int] | pygame.Vector2) -> pygame.Rect:
        return self.SCREEN_RECT.move(round(phone_position[0]), round(phone_position[1]))

    def set_wallpaper(self, wallpaper: pygame.Surface | str | os.PathLike) -> None:
        """Set a wallpaper surface or load one from a path."""
        if isinstance(wallpaper, (str, os.PathLike)):
            wallpaper = pygame.image.load(os.fspath(wallpaper)).convert()
        if not isinstance(wallpaper, pygame.Surface):
            raise TypeError("wallpaper must be a pygame.Surface or image path")
        self.wallpaper = wallpaper.copy()

    def _draw_wallpaper(self, surface: pygame.Surface) -> None:
        if self.wallpaper is None:
            # Simple built-in wallpaper until the game supplies a custom image.
            surface.fill((18, 22, 43, 255))
            width, height = surface.get_size()
            for y in range(height):
                amount = y / max(1, height - 1)
                color = (
                    int(18 + 17 * amount),
                    int(22 + 7 * amount),
                    int(43 + 14 * amount),
                    255,
                )
                pygame.draw.line(surface, color, (0, y), (width - 1, y))
            return

        source_w, source_h = self.wallpaper.get_size()
        target_w, target_h = surface.get_size()
        scale = max(target_w / source_w, target_h / source_h)
        scaled_size = (max(target_w, round(source_w * scale)),
                       max(target_h, round(source_h * scale)))
        image = pygame.transform.smoothscale(self.wallpaper, scaled_size)
        crop = pygame.Rect(0, 0, target_w, target_h)
        crop.center = image.get_rect().center
        surface.blit(image, (0, 0), crop)

    def draw(
        self,
        target: pygame.Surface,
        phone_position: tuple[int, int] | pygame.Vector2,
        draw_contents=None,
    ) -> pygame.Surface:
        """Draw all screen content through the clipped, chamfered mask."""
        screen = pygame.Surface(self.size, pygame.SRCALPHA)
        self._draw_wallpaper(screen)
        if draw_contents is not None:
            draw_contents(screen)
        screen.blit(self.mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        target.blit(screen, self.get_rect(phone_position))
        return screen
