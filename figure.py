class Figure:
    """Базовий клас для всіх геометричних фігур."""

    def dimension(self):
        raise NotImplementedError

    def perimeter(self):
        raise NotImplementedError

    def square(self):
        raise NotImplementedError

    def square_surface(self):
        raise NotImplementedError

    def square_base(self):
        raise NotImplementedError

    def height(self):
        raise NotImplementedError

    def volume(self):
        """Для 2D — площа, для 3D — об'єм."""
        raise NotImplementedError

    def __str__(self):
        return f"{self.__class__.__name__}"
