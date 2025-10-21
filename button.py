"""Об'єкт Кнопка"""
import pygame

class Button:
    """Об'єкт Кнопка"""
    def __init__(self, x, y, width, height, text, color, hover_color, action=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.action = action
        self.font = pygame.font.Font(None, 30)

    def draw(self, screen):
        """Відображення Об'єкт Кнопка"""
        current_color = self.color
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            current_color = self.hover_color
        pygame.draw.rect(screen, current_color, self.rect)
        text_surface = self.font.render(self.text, True, (0, 0, 0)) # Black text
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        """Подія на Об'єкт Кнопка"""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: # Left click
            if self.rect.collidepoint(event.pos):
                if self.action:
                    self.action()
