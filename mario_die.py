"""Об'єкт Маріо прорав"""
import pygame

class MarioDie(pygame.sprite.Sprite):
    """Об'єкт Маріо прорав"""
    def __init__(self, screen, pos_x, pos_y):
        super().__init__()
        self.screen = screen
        self.__img = pygame.image.load('images/mario_die.png').convert_alpha()
        self.rect = self.__img.get_rect()
        self.screen_rect= screen.get_rect()
        self.rect.left = pos_x
        self.rect.bottom = pos_y
        self.__speedy = 5 # швидкість
        self.__max_up = 150 # мах висота
        self.__count_up = 0 # поточна висота
        self._game_over = False # кінець гри чи ні
        self.__time_up = pygame.time.get_ticks() # поточний час

    def output(self):
        """Статичне відображення об'єкта"""
        self.screen.blit(self.__img, self.rect)

    def update(self):
        """Динамічне відображення об'єкта"""
        self.screen.blit(self.__img, self.rect)
        # через 1 секунду змінити позицію
        if pygame.time.get_ticks() - self.__time_up >= 1000: # 1 сек
            if self.__count_up <= self.__max_up: # переміщення вгору
                self.rect.bottom -= self.__speedy
                self.__count_up += self.__speedy
            else: # переміщення вниз
                self.rect.bottom += self.__speedy
                if self.rect.top > self.screen_rect.bottom:
                    self.game_over = True

    @property
    def game_over(self):
        """Отримати _game_over"""
        return self._game_over

    @game_over.setter
    def game_over(self, game_over):
        """Змінити значення _game_over"""
        self._game_over = game_over

    def get_right(self):
        """Отримати координату Х правої сторони об'єкта"""
        return self.rect.right

    def get_top(self):
        """Отримати координату У верхньої сторони об'єкта"""
        return self.rect.top
