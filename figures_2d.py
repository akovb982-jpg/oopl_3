import math
from figure import Figure


class Triangle(Figure):
    """Трикутник — визначається довжинами трьох сторін."""

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def dimension(self):
        return 2

    def perimeter(self):
        return self.a + self.b + self.c

    def square(self):
        s = self.perimeter() / 2
        val = s * (s - self.a) * (s - self.b) * (s - self.c)
        return math.sqrt(val) if val >= 0 else 0.0

    def square_surface(self):
        raise NotImplementedError("Бічна поверхня не визначена для 2D фігури")

    def square_base(self):
        raise NotImplementedError("Площа основи не визначена для 2D фігури")

    def height(self):
        raise NotImplementedError("Висота не визначена для 2D трикутника")

    def volume(self):
        return self.square()

    def __str__(self):
        return f"Triangle(a={self.a}, b={self.b}, c={self.c}), площа={self.square():.4f}"


class Rectangle(Figure):
    """Прямокутник — визначається двома сторонами."""

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def dimension(self):
        return 2

    def perimeter(self):
        return 2 * (self.a + self.b)

    def square(self):
        return self.a * self.b

    def square_surface(self):
        raise NotImplementedError("Бічна поверхня не визначена для 2D фігури")

    def square_base(self):
        raise NotImplementedError("Площа основи не визначена для 2D фігури")

    def height(self):
        raise NotImplementedError("Висота не визначена для 2D прямокутника")

    def volume(self):
        return self.square()

    def __str__(self):
        return f"Rectangle(a={self.a}, b={self.b}), площа={self.square():.4f}"


class Trapeze(Figure):
    """Трапеція — визначається двома основами та двома бічними сторонами."""

    def __init__(self, a, b, c, d):
        # a, b — основи; c, d — бічні сторони
        self.a = a
        self.b = b
        self.c = c
        self.d = d

    def dimension(self):
        return 2

    def perimeter(self):
        return self.a + self.b + self.c + self.d

    def square(self):
        # Формула Герона для трапеції через висоту
        # h через бічні сторони та різницю основ
        diff = abs(self.a - self.b)
        # використовуємо формулу для загальної трапеції
        # h^2 = c^2 - ((a-b)^2 + c^2 - d^2)^2 / (4*(a-b)^2)  — складно
        # Спрощено: якщо рівнобічна, c==d
        if diff == 0:
            h = self.c
        else:
            val = self.c ** 2 - ((diff ** 2 + self.c ** 2 - self.d ** 2) / (2 * diff)) ** 2
            h = math.sqrt(val) if val >= 0 else 0.0
        return (self.a + self.b) / 2 * h

    def square_surface(self):
        raise NotImplementedError("Бічна поверхня не визначена для 2D фігури")

    def square_base(self):
        raise NotImplementedError("Площа основи не визначена для 2D фігури")

    def height(self):
        raise NotImplementedError("Висота не визначена для 2D трапеції")

    def volume(self):
        return self.square()

    def __str__(self):
        return f"Trapeze(a={self.a}, b={self.b}, c={self.c}, d={self.d}), площа={self.square():.4f}"


class Parallelogram(Figure):
    """Паралелограм — визначається двома сторонами та висотою."""

    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self._h = h

    def dimension(self):
        return 2

    def perimeter(self):
        return 2 * (self.a + self.b)

    def square(self):
        return self.a * self._h

    def square_surface(self):
        raise NotImplementedError("Бічна поверхня не визначена для 2D фігури")

    def square_base(self):
        raise NotImplementedError("Площа основи не визначена для 2D фігури")

    def height(self):
        raise NotImplementedError("Висота не визначена як параметр 3D")

    def volume(self):
        return self.square()

    def __str__(self):
        return f"Parallelogram(a={self.a}, b={self.b}, h={self._h}), площа={self.square():.4f}"


class Circle(Figure):
    """Круг — визначається радіусом."""

    def __init__(self, r):
        self.r = r

    def dimension(self):
        return 2

    def perimeter(self):
        return 2 * math.pi * self.r

    def square(self):
        return math.pi * self.r ** 2

    def square_surface(self):
        raise NotImplementedError("Бічна поверхня не визначена для 2D фігури")

    def square_base(self):
        raise NotImplementedError("Площа основи не визначена для 2D фігури")

    def height(self):
        raise NotImplementedError("Висота не визначена для 2D кола")

    def volume(self):
        return self.square()

    def __str__(self):
        return f"Circle(r={self.r}), площа={self.square():.4f}"
