"""Допоміжні функції"""
from mario import Mario
from platform import Platform
from tube import Tube
from dragon import Dragon
from princess import Princess
from gun import Gun
from koopa import Koopa
from goombas import Goombas
from brick import Brick
from sky import Sky


def get_map(level):
    """Створити двомірний список з даних файлу певного рівня"""
    map_list = []
    with open(f".\\levels\\map{level}.txt", "r", encoding="UTF-8") as file:
        for line in file:
            if line == "START\n":
                continue
            if line == "END\n":
                break
            map_list.append(line[:-1:])
    return map_list


def get_game_element(sign, screen, camera, pos_x, pos_y, all_objects, score):
    """Отримати обєкт певного типу з позначення у списку"""
    if sign == "M":
        return Mario(screen, camera, pos_x, pos_y, all_objects, score)
    if sign == "B":
        return Brick(screen, camera, pos_x, pos_y)
    if sign == "D":
        return Dragon(screen, camera, pos_x, pos_y, all_objects)
    if sign == "E":
        return Goombas(screen, camera, pos_x, pos_y, all_objects)
    if sign == "G":
        return Gun(screen, camera, pos_x, pos_y, all_objects)
    if sign == "K":
        return Koopa(screen, camera, pos_x, pos_y, all_objects)
    if sign == "P":
        return Platform(screen, camera, pos_x, pos_y)
    if sign == "S":
        return Sky(screen, camera, pos_x, pos_y)
    if sign == "T":
        return Tube(screen, camera, pos_x, pos_y)
    if sign == "X":
        return Princess(screen, camera, pos_x, pos_y)
    return None
