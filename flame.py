"""Об'єкт Полум'я"""
import pygame

class Flame(pygame.sprite.Sprite):
    """Об'єкт Полум'я"""
    def __init__(self, screen, camera, dragon):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/flame.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.right = dragon.rect.left + 8
        self.rect.top = dragon.rect.top + 18
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)
        self.rect.left -= self.camera.speedx
        self.rect.left -= 1

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right
