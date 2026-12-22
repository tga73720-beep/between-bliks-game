import pygame

class PhoneScreen:
    def __init__(self):
        self.offset = pygame.Vector2(15, 35)
        self.size =(124, 227)

    def get_rect(self, phone_position):
        x = phone_position[0] + self.offset.x
        y = phone_position[1] + self.offset.y
        return pygame.Rect(x, y, *self.size)