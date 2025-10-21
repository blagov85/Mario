"""Об'єкт Гармата"""
import pygame
from bullet import Bullet
import random

class Gun(pygame.sprite.Sprite):
    """Об'єкт Гармата"""
    def __init__(self, screen, camera, pos_x, pos_y, bullets):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/gun.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.left = pos_x
        self.rect.bottom = pos_y
        self.bullets = bullets
        # теперішній час
        self.__time_shot = pygame.time.get_ticks()
        # час між пострілами
        self.__delay_shot = self.random_time()
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)
        self.rect.left -= self.camera.speedx
        time_elapsed = pygame.time.get_ticks()
        # постріл після настання час
        if time_elapsed - self.__time_shot > self.__delay_shot:
            self.shot()
            self.__time_shot = pygame.time.get_ticks()
            self.__delay_shot = self.random_time()

    def shot(self):
        """Постріл"""
        bullet = Bullet(self.screen, self.camera, self)
        self.bullets.add(bullet)

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right

    @staticmethod
    def random_time():
        """Випадковий час 2, 3 або 5 секунд"""
        time_list = [2000, 5000, 7000]
        return random.choice(time_list)
