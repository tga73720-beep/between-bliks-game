from __future__ import annotations

import os
import pygame

from .app_grid import AppGrid
from .phone_screen import PhoneScreen


class PhoneUI:
    """Phone body placement and layered rendering on the game canvas."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        assets_dir = os.path.join(project_dir, "assets", "phone")
        self.phone_image = pygame.image.load(
            os.path.join(assets_dir, "Sprite-body.png")
        ).convert_alpha()
        self.phone_screen = PhoneScreen()
        self.app_grid = AppGrid(assets_dir)
        self.frame_overlay = self._make_frame_overlay()

        body_w, body_h = self.phone_image.get_size()
        self.phone_position = pygame.Vector2(
            screen.get_width() - body_w - 24,
            (screen.get_height() - body_h) // 2,
        )

    def _make_frame_overlay(self) -> pygame.Surface:
        """Keep the bezel above content while removing the sprite's opaque LCD."""
        overlay = self.phone_image.copy()
        outside_screen = pygame.Surface(overlay.get_size(), pygame.SRCALPHA)
        outside_screen.fill((255, 255, 255, 255))
        pygame.draw.polygon(
            outside_screen,
            (0, 0, 0, 0),
            self.phone_screen.SCREEN_POINTS,
        )
        overlay.blit(outside_screen, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        return overlay

    def set_position(self, position: tuple[int, int] | pygame.Vector2) -> None:
        self.phone_position.update(position)

    def move_by(self, dx: int, dy: int) -> None:
        """Move the phone; screen and all child UI use the same parent origin."""
        self.phone_position.x += dx
        self.phone_position.y += dy

    def draw(self) -> None:
        # The source body has an opaque LCD area, so restore its frame as a cutout
        # overlay after the clipped screen has been composited.
        self.screen.blit(self.phone_image, self.phone_position)
        self.phone_screen.draw(
            self.screen,
            self.phone_position,
            self.app_grid.draw,
        )
        self.screen.blit(self.frame_overlay, self.phone_position)
