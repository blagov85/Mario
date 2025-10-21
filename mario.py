"""Об'єкт Маріо"""
import pygame
from platform import Platform
from tube import Tube
from dragon import Dragon
from flame import Flame
from princess import Princess
from gun import Gun
from bullet import Bullet
from koopa import Koopa
from goombas import Goombas
from brick import Brick
from mario_die import MarioDie

class Mario(pygame.sprite.Sprite):
    """Об'єкт Маріо"""
    def __init__(self, screen, camera, pos_x, pos_y, all_objects, score):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/mario.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.centerx = pos_x
        self.rect.bottom = pos_y + 1
        self.speedx = 4 # швидкість по горизонталі
        self.speedy = 8 # швидкість по вертикалі
        self._move_right = False # можна рухатись вправо чи ні
        self._move_left = False # можна рухатись вліво чи ні
        self.img_rvs = pygame.transform.flip(self.image, True, False) # зображення у зворотньому напрямку
        self._look_right = True # статичне зображення погляд вправо чи вліво
        # зображення для анімації рух вліво, вправо, стрибок
        self.__img_mario_move_0 = pygame.image.load('images/mario_move_0.png').convert_alpha()
        self.__img_mario_move_1 = pygame.image.load('images/mario_move_1.png').convert_alpha()
        self.__img_mario_move_2 = pygame.image.load('images/mario_move_2.png').convert_alpha()
        self.__img_mario_move_0_rvs = pygame.transform.flip(self.__img_mario_move_0, True, False)
        self.__img_mario_move_1_rvs = pygame.transform.flip(self.__img_mario_move_1, True, False)
        self.__img_mario_move_2_rvs = pygame.transform.flip(self.__img_mario_move_2, True, False)
        self.__img_mario_jump = pygame.image.load('images/mario_jump.png').convert_alpha()
        self.__img_mario_jump_rvs = pygame.transform.flip(self.__img_mario_jump, True, False)
        self.__is_jump = False # Маріо стрибає чи ні
        self.__max_jump_count = 200 # мах висота стрибка
        self.__jump_count = self.__max_jump_count # поточна висота стрибка
        # анімація вправо та вліво
        self.__move_right_list = [self.__img_mario_move_0,
                                  self.__img_mario_move_1, self.__img_mario_move_2]
        self.__move_left_list = [self.__img_mario_move_0_rvs,
                                 self.__img_mario_move_1_rvs,self.__img_mario_move_2_rvs]
        self.__player_number = 0 # номер зображення в анімації
        self.__tick = 0 # час для зміни анімації
        self.__is_fall = False # Маріо падає чи ні
        self.__is_collide_left = False # звткнення з іншим обєктом зліва
        self.__is_collide_right = False # звткнення з іншим обєктом справа
        self.__is_die = False # Маріо програв
        self.camera = camera
        self.all_objects = all_objects # група всіх обєктів
        self.score = score # текст з балами
        self.__is_win = False # Маріо виграв чи ні


    def __output(self):
        """Статичне відображення об'єкта"""
        if self.look_right:
            self.screen.blit(self.image, self.rect)
        else:
            self.screen.blit(self.img_rvs, self.rect)

    def __move(self, end_map):
        """Переміщення Маріо"""
        if self.__player_number > 2: # затримка анімація
            self.__player_number = 0
        if self._move_right: # рух вправо
            if not self.__is_jump: # без стрибка
                self.screen.blit(self.__move_right_list[self.__player_number], self.rect) # анімація
            if not self.__is_collide_right: # немає зіткнення Маріо з іншими обєктами
                # Маріо у центрі екрану та мапа НЕ ВСЯ створена
                if self.rect.centerx >= self.screen_rect.centerx and not end_map:
                    # рух камерою всіх обєктів навколо Маріо
                    self.rect.centerx = self.screen_rect.centerx
                    self.camera.speedx = self.speedx
                # Маріо не у центрі екрану або мапа ВСЯ створена
                else:
                    if self.rect.right < self.screen_rect.right:
                        self.rect.centerx += self.speedx
                    self.camera.speedx = 0 # швидкіть камери = 0

        elif self._move_left: # рух вправо
            if not self.__is_jump: # без стрибка
                self.screen.blit(self.__move_left_list[self.__player_number], self.rect) # анімація
            # Маріо не у лівого краю екрану та немає зіткнень зліва
            if not self.__is_collide_left and self.rect.left > self.screen_rect.left:
                self.rect.centerx -= self.speedx

        self.__tick += 1 # швидкість анімації
        if self.__tick == 5:
            self.__player_number += 1
            self.__tick = 0

    def __jump_up(self):
        """Стрибок Маріо (процес)"""
        # злбраження в стрибку (вліво/вправо)
        if self.look_right:
            self.screen.blit(self.__img_mario_jump, self.rect)
        else:
            self.screen.blit(self.__img_mario_jump_rvs, self.rect)
        # стрибок - підйом чи спуск
        if self.__jump_count > 0:
            self.rect.bottom -= self.speedy
        else:
            self.rect.bottom += self.speedy
        self.__jump_count -= self.speedy

    def jump(self):
        """Стрибок Маріо (початок)"""
        # Маріо не у стрибку та не впав
        if not self.__is_jump and not self.__is_fall:
            self.__is_jump = True

    def collide(self):
        """Зіткнення Маріо з іншим обєктом"""
        self.fall()
        self.__is_collide_left = False
        self.__is_collide_right = False
        collide = pygame.sprite.spritecollide(self, self.all_objects, False)
        # зіткнення з обєктом групи all_objects
        for obj_ in collide:
            # зіткнення з Платформою, Трубою,Гарматою або Цеглою
            if (issubclass(type(obj_), Platform) or issubclass(type(obj_), Tube) or
                    issubclass(type(obj_), Gun) or issubclass(type(obj_), Brick)):
                # зіткнення зверху обєкта
                if self.rect.bottom - self.speedy <= obj_.rect.top:
                    self.__is_fall = False
                    self.rect.bottom = obj_.rect.top + 1
                    self.__is_jump = False
                    self.__jump_count = self.__max_jump_count
                # зіткнення зліва обєкта
                elif self.rect.right - self.speedx <= obj_.rect.left:
                    self.rect.right = obj_.rect.left
                    self.__is_collide_right = True
                # зіткнення справа обєкта
                elif self.rect.left + self.speedx >= obj_.rect.right:
                    self.rect.left = obj_.rect.right
                    self.__is_collide_left = True
                # зіткнення з Цеглою знизу обєкта
                if issubclass(type(obj_), Brick):
                    if self.rect.top + self.speedy >= obj_.rect.top:
                        self.__jump_count = -1 # падіння донизу
            # зіткнення з Goombas, Koopa, Гарматою або Кулею
            elif (issubclass(type(obj_), Goombas) or issubclass(type(obj_), Koopa) or
                  issubclass(type(obj_), Bullet)):
                # зіткнення зверху обєкта
                if self.rect.bottom - self.speedy <= obj_.rect.top:
                    obj_.kill()
                    self.score.text = str(int(self.score.text) + 100)
                # зіткнення зліва, справа або зверху обєкта
                elif (self.rect.right - self.speedx <= obj_.rect.left or
                        self.rect.left + self.speedx >= obj_.rect.right or
                        self.rect.top + self.speedy >= obj_.rect.top):
                    self.all_objects.add(MarioDie(self.screen, self.rect.left, self.rect.bottom))
                    self.__is_die = True
            # зіткнення з Драконом або Полумям
            elif issubclass(type(obj_), Flame) or issubclass(type(obj_), Dragon):
                self.all_objects.add(MarioDie(self.screen, self.rect.left, self.rect.bottom))
                self.__is_die = True
            # зіткнення з Принцесою
            elif issubclass(type(obj_), Princess):
                self.__is_collide_right = True
                if not self.__is_jump:
                    self.__is_win = True # Маріо виграв

    def update(self, end_map):
        """Динамічне відображення об'єкта"""
        self.camera.speedx = 0
        # Маріо впав у прірву
        if self.rect.top > self.screen_rect.bottom:
            self.__is_die = True # Маріо програв
        if not self.__is_die: # Маріо НЕ програв
            # Маріо не рухається
            if not self._move_right and not self._move_left:
                self.__output()
            else: # Маріо рухається
                self.__move(end_map)
            if self.__is_jump: # Маріо у стрибку
                self.__jump_up() # Процес підйому або спуску
            elif self.__is_fall: # Маріо впав
                self.rect.top += 7 # Швидкість падіння
            self.collide() # Зіткнення

    def fall(self):
        """Падіння після стрибка Маріо"""
        if not self.__is_jump:
            self.__is_fall = True

    @property
    def look_right(self):
        """Отримати - Статика після руху вправо"""
        return self._look_right

    @look_right.setter
    def look_right(self, look_right):
        """Записати - Статика після руху вправо"""
        self._look_right = look_right

    @property
    def move_right(self):
        """Отримати - Переміщення вправо"""
        return self._move_right

    @move_right.setter
    def move_right(self, m_right):
        """Записати - Переміщення вправо"""
        self._move_right = m_right

    @property
    def move_left(self):
        """Отримати - Переміщення вліо"""
        return self._move_left

    @move_left.setter
    def move_left(self, m_left):
        """Записати - Переміщення вліво"""
        self._move_left = m_left

    def get_die(self):
        """Отримати - Маріо програв чи ні"""
        return self.__is_die

    def get_win(self):
        """Отримати - Маріо виграв чи ні"""
        return self.__is_win
