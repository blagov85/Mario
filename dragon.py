"""Об'єкт Дракон"""
import pygame
import random
from flame import Flame

class Dragon(pygame.sprite.Sprite):
    """Об'єкт Дракон"""
    def __init__(self, screen, camera, pos_x, pos_y, flames):
        super().__init__()
        self.screen = screen
        self.image = pygame.image.load('images/dragon.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.left = pos_x
        self.rect.bottom = pos_y
        # квадрат переміщення обєкта
        self.__start_x = self.rect.left
        self.__end_x = self.rect.left - 64
        self.__start_y = self.rect.bottom
        self.__end_y = self.rect.bottom - 64
        self.__move_right = False # переміщення вправо си вліво
        self.__move_x = False # можливість переміщення по горизонталі
        self.__move_up = False # переміщення вгору чи донизу
        self.__move_y = False # можливість переміщення по вертикалі
        self.__time_move_x = pygame.time.get_ticks() # поточний час
        self.__time_move_y = pygame.time.get_ticks() # поточний час
        self.__delay_move_x = self.random_time()  # затримка переміщення по горизонталі
        self.__delay_move_y = self.random_time() # затримка переміщення по верьткалі
        self.flames = flames # об'єкт Полум'я
        self.__time_flame = pygame.time.get_ticks() # поточний час
        self.__delay_flame = self.random_time() # затримка появи Полум'я
        self.camera = camera

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.image, self.rect)
        self.rect.left -= self.camera.speedx # переміщення положення за камерою
        self.__start_x -= self.camera.speedx # переміщення початку Х квдрату за камерою
        self.__end_x -= self.camera.speedx # переміщення кінця Х квдрату за камерою
        time_elapsed = pygame.time.get_ticks() # поточний час
        if time_elapsed - self.__time_move_x >= self.__delay_move_x: # час затримки переміщення Х
            self.__move_x = True
        if time_elapsed - self.__time_move_y >= self.__delay_move_y: # час затримки переміщення У
            self.__move_y = True
        self.move_x() # переміщення по горизонталі
        self.move_y() # переміщення по вертикалі
        if time_elapsed - self.__time_flame > self.__delay_flame: # затримка появи Полумя
            self.flame()


    def move_x(self):
        """Переміщення по горизонталі"""
        if self.__move_x:
            if self.rect.left >= self.__start_x: # Дракон на початку квадрату переміщення Х
                self.__move_right = False
            elif self.rect.left <= self.__end_x: # Дракон на кінці квадрату переміщення Х
                self.__move_right = True
            if self.__move_right:
                self.rect.left += 1
            else:
                self.rect.left -= 1
                # Дракон на початку квадрату переміщення Х або на кінці квадрату переміщення Х
            if self.rect.left >= self.__start_x or self.rect.left <= self.__end_x:
                # Дракон на початку квадрату переміщення Х
                self.__move_x = False
                self.__time_move_x = pygame.time.get_ticks()
                self.__delay_move_x = self.random_time()

    def move_y(self):
        """Переміщення по вертикалі"""
        if self.__move_y:
            if self.rect.bottom == self.__start_y: # Дракон на початку квадрату переміщення У
                self.__move_up = True
            elif self.rect.bottom == self.__end_y: # Дракон на кінці квадрату переміщення У
                self.__move_up = False
            if self.__move_up:
                self.rect.bottom -= 1
            else:
                self.rect.bottom += 1
            # Дракон на початку квадрату переміщення У або на кінці квадрату переміщення У
            if self.rect.bottom in (self.__start_y,  self.__end_y):
                self.__move_y = False
                self.__time_move_y = pygame.time.get_ticks()
                self.__delay_move_y = self.random_time()

    def flame(self):
        """об'єкт Полум'я"""
        flame = Flame(self.screen, self.camera, self) # створити об'єкт Полум'я
        self.flames.add(flame)
        self.__time_flame = pygame.time.get_ticks() # поточний час
        self.__delay_flame = self.random_time() # випадковий час затримки

    @staticmethod
    def random_time():
        """Генерує випадковий час"""
        time_list = [2000, 3000, 5000]
        return random.choice(time_list)

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right
