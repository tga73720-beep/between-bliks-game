import pygame

class PhoneUI():
    def __init__(self, screen):
        self.screen = screen
        self.phone_image = pygame.image.load("assets/phone/Sprite-body.png").convert_alpha()
    def draw(self):
        self.screen.blit(self.phone_image, (100, 50))