"""Об'єкт Лічильник балів"""
import pygame

class Score:
    """Об'єкт Лічильник балів"""
    def __init__(self, screen):
        self.screen = screen
        self.__text_content = "0"
        self.font = pygame.font.SysFont("Arial", 20)
        self.text_surface = self.font.render(self.__text_content, True, (255, 255, 255))
        self.text_rect = self.text_surface.get_rect(center=(950, 20))

    def output(self):
        """Статичне відображення об'єкта"""
        self.text_surface = self.font.render(self.__text_content, True, (255, 255, 255))
        self.screen.blit(self.text_surface, self.text_rect)

    @property
    def text(self):
        """Отримати текст"""
        return self.__text_content

    @text.setter
    def text(self, text):
        """Записати текст"""
        self.__text_content = text
