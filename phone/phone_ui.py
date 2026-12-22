import pygame

from .phone_screen import PhoneScreen

class PhoneUI():
    def __init__(self, screen):
        self.screen = screen
        self.phone_image = pygame.image.load("../assets/phone/Sprite-body.png").convert_alpha()
        self.sms_icon = pygame.image.load("assets/phone/Sprite-sms.png").convert_alpha()
        self.myself_icon = pygame.image.load("assets/phone/Sprite-myself.png").convert_alpha()
        self.photo_icon = pygame.image.load("assets/phone/Sprite-photo.png").convert_alpha()
        self.phone_position = (100, 50)
        self.phone_screen = PhoneScreen()
    def draw(self):
    # Рисуем корпус
        self.screen.blit(self.phone_image, self.phone_position)

    # Получаем положение экрана относительно корпуса
        screen_rect = self.phone_screen.get_rect(self.phone_position)

    # Создаём отдельную поверхность экрана
        screen_surface = pygame.Surface(
            self.phone_screen.size,
            pygame.SRCALPHA
        )
        screen_surface.fill((40, 100, 180, 180))

    # Размещаем экран внутри корпуса
        self.screen.blit(screen_surface, screen_rect.topleft)