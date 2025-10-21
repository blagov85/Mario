"""Об'єкт Принцеса"""
import pygame

class Princess(pygame.sprite.Sprite):
    """Об'єкт Принцеса"""
    def __init__(self, screen, camera, pos_x, pos_y):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/princess.png').convert_alpha()
        self.rect_img = self.image.get_rect() # прямокутник з зображенням
        self.screen_rect= screen.get_rect()
        self.rect_img.left = pos_x
        self.rect_img.bottom = pos_y + 14
        # прямокутник великий для collide
        self.rect = pygame.Rect(self.rect_img.left, 0, self.rect_img.width, self.rect_img.top)
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.image, self.rect_img)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.image, self.rect_img)
        self.rect_img.left -= self.camera.speedx
        self.rect.left -= self.camera.speedx

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right
