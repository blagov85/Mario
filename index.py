"""Запускгри Маріо"""
import sys
import pygame

from mario import Mario
from mario_die import MarioDie
from koopa import Koopa
from goombas import Goombas
from camera import Camera
from marker import Marker
from utils import get_map, get_game_element
from button import Button
from score import Score

def button_click():
    """Нова гра при натисненні на кнопку Нова гра"""
    global new_game
    new_game = True


pygame.init()
SIZE_SCREEN = (1024, 640) # розмір екрану
COLOR_SCREEN = (0, 101, 179) # фон екрану

screen = pygame.display.set_mode(SIZE_SCREEN)
pygame.display.set_caption("Mario")
font = pygame.font.SysFont("Arial", 30) # шрифт екрану

# повідомлення по центру екрана
text_content = "Ви виграли!"
text_surface = font.render(text_content, True, (255, 255, 255))
text_rect = text_surface.get_rect(center=(512, 250))

clock = pygame.time.Clock()
FPS = 60 # кількість кадріві

GAME_CELL = 32 # кількість пікселів в одиниці гри
all_objects = pygame.sprite.Group() # група всіх обєктів, крім Маріо
goombas_group = pygame.sprite.Group() # група обєктів Goombas
koopa_group = pygame.sprite.Group() # група обєктів Koopa
# опис змінних
camera = pygame.sprite.Sprite
marker = pygame.sprite.Sprite
mario = pygame.sprite.Sprite
map_element = pygame.sprite.Sprite
score = object()

map_data = get_map(1) # двомірний список обєктів гри
len_map = len(map_data[0]) # кількість елементів списку першого рядка
column_create = 33 # відобразити одразу 33 стовпця двомірного списку
# кнопка Нова Гра
button = Button(437, 300, 150, 50, "Нова гра", "RED", "YELLOW", button_click)

new_game = True # Нова гра
end_map = False
while True:
    if new_game: # Нова гра
        # Очищення груп
        all_objects.empty()
        goombas_group.empty()
        koopa_group.empty()
        # Створення потрібнх обєктів
        camera = Camera()
        marker = Marker(screen, camera, GAME_CELL)
        mario = pygame.sprite.Sprite
        map_element = pygame.sprite.Sprite
        score = Score(screen)
        column_create = 33
        end_map = False # ще не кінець мапи (двомірного списку) обєктів гри
        for i in range(0, 20): # 20 рядків
            for j in range(0, column_create): # column_create стовпців
                if map_data[i][j] != "-": # не пусте значення мапи
                    # створення обєкта гри з позначення мапи
                    map_element = get_game_element(map_data[i][j], screen, camera, j * GAME_CELL,
                                                   (i + 1) * GAME_CELL - 1, all_objects, score)
                    if isinstance(map_element, Mario):
                        mario = map_element
                    else:
                        # додати обєкт до груп
                        all_objects.add(map_element)
                        if isinstance(map_element, Goombas):
                            goombas_group.add(map_element)
                        elif isinstance(map_element, Koopa):
                            koopa_group.add(map_element)
        new_game = False # Нова гра почалась

    # події гри
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                # натиснута клавіша вліво та Маріо ще не виграв
                if not mario.get_win():
                    mario.look_right = False
                    mario.move_left = True
            elif event.key == pygame.K_RIGHT:
                # натиснута клавіша вправо та Маріо ще не виграв
                if not mario.get_win():
                    mario.look_right = True
                    mario.move_right = True
            if event.key == pygame.K_SPACE:
                # натиснута клавіша Пробіл (стрибок) та Маріо ще не виграв
                if not mario.get_win():
                    mario.jump()
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                mario.move_left = False
            elif event.key == pygame.K_RIGHT:
                mario.move_right = False
        button.handle_event(event)

    screen.fill(COLOR_SCREEN)
    # Маріо програв або виграв
    if mario.get_win() or mario.get_die():
        if mario.get_win():
            text_content = "Ви виграли!"
        elif mario.get_die():
            text_content = "Ви програли!"
        text_surface = font.render(text_content, True, (255, 255, 255))
        screen.blit(text_surface, text_rect)
        button.draw(screen)

    # обробка кожного обєкта гри (крім Маріо)
    for obj_game in all_objects.sprites():
        if mario.get_die():
            if isinstance(obj_game, MarioDie):
                obj_game.update()
            else:
                # Статичне відображення обєкту
                # Всі обєкти нерухому
                obj_game.output()
        elif mario.get_win():
            # Маріо виграв - кінець гри
            # Статичне відображення обєкту
            # Всі обєкти нерухому
            obj_game.output()
        else:
            # Обєкт вийшов за ліву межу екрану - видалити
            if obj_game.get_right() < screen.get_rect().left:
                obj_game.kill()
            elif (isinstance(obj_game, (Goombas, Koopa)) and
                obj_game.get_top() > screen.get_rect().bottom):
                    obj_game.kill() # Обєкт Goombas або Koopa впав - вийшов за нижню межу екрану - видалити
            else:
                # відлбразити обєкт
                obj_game.update()
    mario.update(end_map) # відобразити Маріо(карта закінчилась чи ні)
    marker.update() # відлбразити Маркер
    score.output() # відлбразити Текст балів

    collisions =  pygame.sprite.groupcollide(goombas_group, koopa_group, False, False)
    # колізія обєктів групи Goombas та Koopa
    if collisions:
        for sprite_a, sprite_b in collisions.items():
            # виконати метод цих обєктів при колізії
            sprite_a.collide_mobj()
            sprite_b[0].collide_mobj(sprite_a)

    # обєкт Маркер в межах екрану справа
    if marker.get_left() < screen.get_rect().right:
        # не всі стовпчики мапи відображені на екрані
        if column_create < len_map:
            for i in range(0, 20):
                if map_data[i][column_create] != "-":
                    # створити обєкт з позначення файлу
                    map_element = get_game_element(map_data[i][column_create],
                                                   screen, camera, marker.get_left(),
                                                   (i + 1) * GAME_CELL - 1, all_objects, score)
                    if isinstance(map_element, Mario):
                        mario = map_element
                    else:
                        all_objects.add(map_element)
                        if isinstance(map_element, Goombas):
                            goombas_group.add(map_element)
                        elif isinstance(map_element, Koopa):
                            koopa_group.add(map_element)
        # всі стовпчики мапи відображені на екрані
        elif column_create == len_map:
            end_map = True
        column_create += 1 # оброблено стовпців +1
        marker.next_block() # перемістити Маркер справа (поза екраном)

    pygame.display.flip()
    clock.tick(FPS)
