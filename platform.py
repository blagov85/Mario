"""Об'єкт Платформа"""
import pygame

class Platform(pygame.sprite.Sprite):
    """Об'єкт Платформа"""
    def __init__(self, screen, camera, pos_x, pos_y):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/platform.png').convert_alpha()
        self.image.set_colorkey('WHITE')
        self.rect = self.image.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.left = pos_x
        self.rect.bottom = pos_y
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)
        self.rect.left -= self.camera.speedx

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right
