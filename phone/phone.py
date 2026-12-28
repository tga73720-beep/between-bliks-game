import pygame


class Phone:
    """Phone visibility state and its single keyboard event handler."""

    def __init__(self):
        self.is_open = False

    def open(self) -> None:
        self.is_open = True

    def close(self) -> None:
        self.is_open = False

    def handle_event(self, event: pygame.event.Event, can_toggle: bool = True) -> bool:
        """Toggle on P only in a state where the game allows phone access."""
        if (
            can_toggle
            and event.type == pygame.KEYDOWN
            and event.key == pygame.K_p
        ):
            self.is_open = not self.is_open
            return True
        return False
