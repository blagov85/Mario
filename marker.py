"""
Об'єкт Маркер
за певної умови його положення створити нові обєкти на екрані
"""
import pygame

class Marker:
    """Об'єкт Маркер"""
    def __init__(self, screen, camera, game_cell):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.rect = pygame.Rect(self.screen_rect.right, self.screen_rect.bottom - 1, game_cell, 1)
        self.camera = camera

    def update(self):
        """Динамічне відображення об'єкта"""
        self.rect.left -= self.camera.speedx

    def next_block(self):
        """Перемістити Маркер справа від теперішнього положення (за екран)"""
        self.rect.left = self.rect.right

    def get_left(self):
        """Отримати координату Х лівої сторони об'єкта"""
        return self.rect.left
