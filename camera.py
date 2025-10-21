"""Об'єкт Камера"""
class Camera:
    """Об'єкт Камера"""
    def __init__(self):
        self._speedx = 0

    @property
    def speedx(self):
        """Отримати швидкість Камери"""
        return self._speedx

    @speedx.setter
    def speedx(self, speedx):
        """Змінити швидкість Камери"""
        self._speedx = speedx
