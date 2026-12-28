from __future__ import annotations

import os
import pygame


class AppGrid:
    """Phone status bar and application icons, positioned within the screen."""

    APPS = (
        ("Сообщения", "Sprite-sms.png"),
        ("Я", "Sprite-myself.png"),
        ("Фото", "Sprite-photo.png"),
        ("Записи", "Sprite-notebook.png"),
    )

    def __init__(self, assets_dir: str):
        self.icons = {
            name: pygame.image.load(os.path.join(assets_dir, filename)).convert_alpha()
            for name, filename in self.APPS
        }
        self.network_icon = pygame.image.load(
            os.path.join(assets_dir, "Sprite-network.png")
        ).convert_alpha()
        self.energy_icon = pygame.image.load(
            os.path.join(assets_dir, "Sprite-energi.png")
        ).convert_alpha()
        self.label_font = pygame.font.Font(None, 14)

    def draw(self, screen: pygame.Surface) -> None:
        width, _ = screen.get_size()
        screen.blit(self.network_icon, (7, 5))
        screen.blit(self.energy_icon, (width - self.energy_icon.get_width() - 7, 5))

        icon_w, icon_h = next(iter(self.icons.values())).get_size()
        columns = 2
        rows = 2
        cell_w = width // columns
        start_y = 42
        row_gap = 79
        for index, (label, _) in enumerate(self.APPS):
            row, column = divmod(index, columns)
            icon = self.icons[label]
            x = column * cell_w + (cell_w - icon_w) // 2
            y = start_y + row * row_gap
            screen.blit(icon, (x, y))
            text = self.label_font.render(label, True, (242, 240, 234))
            tx = column * cell_w + (cell_w - text.get_width()) // 2
            screen.blit(text, (tx, y + icon_h + 3))
