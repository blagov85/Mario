"""Об'єкт Goombas"""
import pygame
from platform import Platform
from tube import Tube
from gun import Gun

class Goombas(pygame.sprite.Sprite):
    """Об'єкт Goombas"""
    def __init__(self, screen, camera, pos_x, pos_y, all_objects):
        super().__init__()
        self.screen = screen
        self.__img_goombas0 = pygame.image.load('images/goombas0.png').convert_alpha()
        self.__img_goombas1 = pygame.image.load('images/goombas1.png').convert_alpha()
        self.rect = self.__img_goombas0.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.left = pos_x
        self.rect.bottom = pos_y
        self.__speedx = 1 # швидкість пересування
        self.__speedy_fall = 7 # швидкість падіння
        self.__move_list = [self.__img_goombas0, self.__img_goombas1] # анімація
        self._move_right = False # переміщення вправо або вліво
        self.__obj_frame = 0 # номер rect
        self.__tick = 0 # час
        self.__speed_slowdown = 2 # сповільнення
        self.__is_collide = False # зіткнення чи ні
        self.__all_objects = all_objects # група всіх обєктів
        self.__is_fall = False # падіння чи ні
        self.camera = camera


    def output(self):
        """Статичне відображення об'єкта"""
        if self.__obj_frame > 1:
            self.__obj_frame = 0
        self.screen.blit(self.__move_list[self.__obj_frame], self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.rect.left -= self.camera.speedx
        if abs(self.__speed_slowdown) == 2: # сповільнення швидкості
            if self.__is_collide:
                self.__speedx = -self.__speedx
            self.rect.left -= self.__speedx
            self.__speed_slowdown = 0
        self.__speed_slowdown += self.__speedx
        if self.__obj_frame > 1: # номер зображення
            self.__obj_frame = 0
        self.screen.blit(self.__move_list[self.__obj_frame], self.rect)
        self.__tick += 1
        if self.__tick == 20: # анімація кожний 20-й тік
            self.__obj_frame += 1
            self.__tick = 0
        if self.__is_fall: # падіння
            self.rect.top += self.__speedy_fall
        self.collide_sobj() # зіткнення з статичним обєктом

    def fall(self):
        """Падіння"""
        self.__is_fall = True

    def collide_sobj(self):
        """Зіткнення зі статичним обєктом """
        self.fall()
        self.__is_collide = False
        collide = pygame.sprite.spritecollide(self, self.__all_objects, False)
        for obj_ in collide:
            if issubclass(type(obj_), Platform): # зіткнення з Платформою
                if self.rect.bottom - self.__speedy_fall <= obj_.rect.top: # зверху платформи
                    self.__is_fall = False
                    self.rect.bottom = obj_.rect.top + 1
                elif (self.rect.right - self.__speedx <= obj_.rect.left or
                      self.rect.left + self.__speedx >= obj_.rect.right):
                    # зліва, зправа або знизу платформи
                    self.rect.right = obj_.rect.left
                    self.__is_collide = True
            elif issubclass(type(obj_), Tube) or issubclass(type(obj_), Gun):
                # зіткнення з Трубою або Гарматою
                self.__is_fall = False
                self.__is_collide = True

    def collide_mobj(self):
        """Зіткнення з рухомим обєктом """
        self.__is_fall = False
        self.__is_collide = True

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right

    def get_top(self):
        """Отримати координату У верхньої сторони об'єкта"""
        return self.rect.top
