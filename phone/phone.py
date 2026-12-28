import pygame
import os


class Phone:
    """Phone visibility state and its single keyboard event handler."""

    def __init__(self):
        self.is_open = False
    
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sound_path = os.path.join(base_dir, "assets", "phone", "phone_open.mp3")

        self.open_sound = pygame.mixer.Sound(sound_path)

    def open(self) -> None:
        self.is_open = True
        self.open_sound.play()

    def close(self) -> None:
        self.is_open = False
        self.open_sound.play()

    def handle_event(self, event: pygame.event.Event, can_toggle: bool = True) -> bool:
        """Toggle on P only in a state where the game allows phone access."""
        if (
            can_toggle
            and event.type == pygame.KEYDOWN
            and event.key == pygame.K_p
        ):
            if self.is_open:
                self.close()
            else:
                self.open()

            return True

        return False