"""Об'єкт Куля"""
import pygame

class Bullet(pygame.sprite.Sprite):
    """Об'єкт Куля"""
    def __init__(self, screen, camera, gun):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/bullet.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.right = gun.rect.left
        self.rect.top = gun.rect.top + 2
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)
        self.rect.left -= self.camera.speedx
        self.rect.left -= 2

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right
