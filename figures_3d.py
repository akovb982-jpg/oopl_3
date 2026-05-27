import math
from figures_2d import Triangle, Rectangle, Circle


from figure import Figure


class Ball(Figure):
    """Куля — визначається радіусом."""

    def __init__(self, r):
        self.r = r

    def dimension(self):
        return 3

    def perimeter(self):
        raise NotImplementedError("Периметр не визначений для 3D фігури")

    def square(self):
        raise NotImplementedError("Площа не визначена для 3D фігури")

    def square_surface(self):
        return 4 * math.pi * self.r ** 2

    def square_base(self):
        raise NotImplementedError("Площа основи не визначена для кулі")

    def height(self):
        return 2 * self.r

    def volume(self):
        return (4 / 3) * math.pi * self.r ** 3

    def __str__(self):
        return f"Ball(r={self.r}), об'єм={self.volume():.4f}"


class TriangularPyramid(Triangle):
    """Трикутна піраміда — підклас Трикутника.
    Правильна трикутна піраміда: основа — правильний трикутник (a=b=c),
    задається стороною основи та висотою.
    """

    def __init__(self, a, h):
        super().__init__(a, a, a)  # рівносторонній трикутник в основі
        self._h = h

    def dimension(self):
        return 3

    def perimeter(self):
        raise NotImplementedError("Периметр не визначений для 3D фігури")

    def square(self):
        raise NotImplementedError("Площа перерізу не визначена для 3D фігури")

    def square_base(self):
        return super().square()  # площа трикутної основи

    def square_surface(self):
        # Апофема бічної грані
        apothem = math.sqrt(self._h ** 2 + (self.a / (2 * math.sqrt(3))) ** 2)
        return (3 * self.a * apothem) / 2

    def height(self):
        return self._h

    def volume(self):
        return (1 / 3) * self.square_base() * self._h

    def __str__(self):
        return f"TriangularPyramid(a={self.a}, h={self._h}), об'єм={self.volume():.4f}"


class QuadrangularPyramid(Rectangle):
    """Чотирикутна піраміда — підклас Прямокутника.
    Правильна піраміда в основі прямокутник, задається двома сторонами та висотою.
    """

    def __init__(self, a, b, h):
        super().__init__(a, b)
        self._h = h

    def dimension(self):
        return 3

    def perimeter(self):
        raise NotImplementedError("Периметр не визначений для 3D фігури")

    def square(self):
        raise NotImplementedError("Площа перерізу не визначена для 3D фігури")

    def square_base(self):
        return super().square()  # площа прямокутної основи

    def square_surface(self):
        # Сума площ чотирьох трикутних граней
        apothem_a = math.sqrt(self._h ** 2 + (self.b / 2) ** 2)
        apothem_b = math.sqrt(self._h ** 2 + (self.a / 2) ** 2)
        return self.a * apothem_a + self.b * apothem_b

    def height(self):
        return self._h

    def volume(self):
        return (1 / 3) * self.square_base() * self._h

    def __str__(self):
        return f"QuadrangularPyramid(a={self.a}, b={self.b}, h={self._h}), об'єм={self.volume():.4f}"


class RectangularParallelepiped(Rectangle):
    """Прямокутний паралелепіпед — підклас Прямокутника,
    визначається трьома ребрами.
    """

    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c

    def dimension(self):
        return 3

    def perimeter(self):
        raise NotImplementedError("Периметр не визначений для 3D фігури")

    def square(self):
        raise NotImplementedError("Площа перерізу не визначена для 3D фігури")

    def square_base(self):
        return super().square()  # a * b

    def square_surface(self):
        return 2 * (self.a * self.b + self.b * self.c + self.a * self.c)

    def height(self):
        return self.c

    def volume(self):
        return self.a * self.b * self.c

    def __str__(self):
        return f"RectangularParallelepiped(a={self.a}, b={self.b}, c={self.c}), об'єм={self.volume():.4f}"


class Cone(Circle):
    """Конус — підклас Кола.
    Правильний конус: задається радіусом основи та висотою.
    """

    def __init__(self, r, h):
        super().__init__(r)
        self._h = h

    def dimension(self):
        return 3

    def perimeter(self):
        raise NotImplementedError("Периметр не визначений для 3D фігури")

    def square(self):
        raise NotImplementedError("Площа перерізу не визначена для 3D фігури")

    def square_base(self):
        return super().square()  # π * r²

    def square_surface(self):
        l = math.sqrt(self.r ** 2 + self._h ** 2)  # твірна
        return math.pi * self.r * l

    def height(self):
        return self._h

    def volume(self):
        return (1 / 3) * self.square_base() * self._h

    def __str__(self):
        return f"Cone(r={self.r}, h={self._h}), об'єм={self.volume():.4f}"


class TriangularPrism(Triangle):
    """Трикутна призма — підклас Трикутника.
    Пряма призма з трикутною основою, задається трьома сторонами основи та висотою.
    """

    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self._h = h

    def dimension(self):
        return 3

    def perimeter(self):
        raise NotImplementedError("Периметр не визначений для 3D фігури")

    def square(self):
        raise NotImplementedError("Площа перерізу не визначена для 3D фігури")

    def square_base(self):
        return super().square()  # площа трикутної основи

    def square_surface(self):
        return (self.a + self.b + self.c) * self._h

    def height(self):
        return self._h

    def volume(self):
        return self.square_base() * self._h

    def __str__(self):
        return f"TriangularPrism(a={self.a}, b={self.b}, c={self.c}, h={self._h}), об'єм={self.volume():.4f}"
