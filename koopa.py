"""Об'єкт Koopa"""
import pygame
from platform import Platform
from tube import Tube
from gun import Gun
from brick import Brick

class Koopa(pygame.sprite.Sprite):
    """Об'єкт Koopa"""
    def __init__(self, screen, camera, pos_x, pos_y, all_objects):
        super().__init__()
        self.screen = screen
        self.__img_koopa0 = pygame.image.load('images/koopa0.png').convert_alpha()
        self.__img_koopa1 = pygame.image.load('images/koopa1.png').convert_alpha()
        self.__img_koopa0_rvs = pygame.transform.flip(self.__img_koopa0, True, False)
        self.__img_koopa1_rvs = pygame.transform.flip(self.__img_koopa1, True, False)
        self.rect = self.__img_koopa0.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.left = pos_x
        self.rect.bottom = pos_y
        self.__speedx = 1  # швидкість пересування по горизонталі
        self.__speedy = 1 # швидкість пересування по вертикалі
        self.__max_fly_count = 170 # мах висота польоту
        self.__up_count = self.__max_fly_count # поточна висота
        self.rect.bottom = self.screen_rect.bottom - 64
        self.__move_left_list = [self.__img_koopa0, self.__img_koopa1] # анімація напрям вліво
        self.__move_right_list = [self.__img_koopa0_rvs, self.__img_koopa1_rvs]#анімац напрям вправо
        self.__move_right = False # переміщення вправо або вліво
        self.__obj_frame = 0 # номер rect
        self.__tick = 0 # час
        self.__all_objects = all_objects # група всіх обєктів
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        if self.__obj_frame > 1:
            self.__obj_frame = 0
        if self.__move_right:
            self.screen.blit(self.__move_right_list[self.__obj_frame], self.rect)
        else:
            self.screen.blit(self.__move_left_list[self.__obj_frame], self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.rect.left -= self.camera.speedx
        if self.__obj_frame > 1: # номер зображення
            self.__obj_frame = 0
        if self.__move_right:
            self.screen.blit(self.__move_right_list[self.__obj_frame], self.rect)
            self.rect.left += self.__speedx
        else:
            self.screen.blit(self.__move_left_list[self.__obj_frame], self.rect)
            self.rect.left -= self.__speedx
        if self.__up_count > 0: # підйом догори
            self.rect.bottom -= self.__speedy
        else: # спуск донизу
            self.rect.bottom += self.__speedy
        self.__up_count -= self.__speedy
        self.__tick += 1
        if self.__tick == 20: # анімація кожний 20-й тік
            self.__obj_frame += 1
            self.__tick = 0
        self.collide_sobj() # зіткнення з статичним обєктом

    def collide_sobj(self):
        """Зіткнення зі статичним обєктом """
        collide = pygame.sprite.spritecollide(self, self.__all_objects, False)
        for obj_ in collide:
            if (issubclass(type(obj_), Platform) or issubclass(type(obj_), Tube) or
                    issubclass(type(obj_), Gun) or issubclass(type(obj_), Brick)):
                # зіткнення з Платформою, Трубою, Гарматою чи Цеглою
                if self.rect.bottom - self.__speedy <= obj_.rect.top: # зіткнення зверху обєкта
                    self.__up_count = self.__max_fly_count
                elif self.rect.top + self.__speedy >= obj_.rect.bottom: # зіткнення знизу обєкта
                    self.__up_count = 0
                if (self.rect.left + self.__speedy >= obj_.rect.right or
                        self.rect.right - self.__speedy <= obj_.rect.left):
                    # зіткнення зліва чи справа
                    if self.__move_right:
                        self.__move_right = False
                    else:
                        self.__move_right = True

    def collide_mobj(self, obj_):
        """Зіткнення з рухомим обєктом """
        if self.rect.bottom - self.__speedy <= obj_.rect.top: # зіткнення зверху обєкта
            self.__up_count = self.__max_fly_count
        elif self.rect.top + self.__speedy >= obj_.rect.bottom: # зіткнення інизу обєкта
            self.__up_count = 0
        if (self.rect.left + self.__speedy >= obj_.rect.right or
                self.rect.right - self.__speedy <= obj_.rect.left): # зіткнення збоку обєкта
            if self.__move_right:
                self.__move_right = False
            else:
                self.__move_right = True

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right

    def get_top(self):
        """Отримати координату У верхньої сторони об'єкта"""
        return self.rect.top
