import sys
import os
from figures_2d import Triangle, Rectangle, Trapeze, Parallelogram, Circle
from figures_3d import (Ball, TriangularPyramid, QuadrangularPyramid,
                         RectangularParallelepiped, Cone, TriangularPrism)

# Словник відповідності назв з файлу до класів
FIGURE_MAP = {
    "Triangle":                  Triangle,
    "Rectangle":                 Rectangle,
    "Trapeze":                   Trapeze,
    "Parallelogram":             Parallelogram,
    "Circle":                    Circle,
    "Ball":                      Ball,
    "TriangularPyramid":         TriangularPyramid,
    "QuadrangularPyramid":       QuadrangularPyramid,
    "RectangularParallelepiped": RectangularParallelepiped,
    "Cone":                      Cone,
    "TriangularPrism":           TriangularPrism,
}


def parse_figures(filename):
    """Зчитує фігури з файлу. Повертає список об'єктів Figure."""
    figures = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            name = parts[0]
            params = [float(x) for x in parts[1:]]
            cls = FIGURE_MAP.get(name)
            if cls is None:
                print(f"  [!] Невідома фігура: {name}")
                continue
            try:
                obj = cls(*params)
                figures.append(obj)
            except Exception as e:
                print(f"  [!] Помилка створення {name}{tuple(params)}: {e}")
    return figures


def find_max_figure(figures):
    """Знаходить фігуру з найбільшою мірою (volume)."""
    valid = []
    for fig in figures:
        try:
            v = fig.volume()
            if v is not None and v >= 0:
                valid.append((v, fig))
        except Exception:
            pass
    if not valid:
        return None, None
    return max(valid, key=lambda x: x[0])


def process_file(filename):
    print(f"\n{'='*60}")
    print(f"Файл: {filename}")
    print(f"{'='*60}")

    if not os.path.exists(filename):
        print("  Файл не знайдено!")
        return

    figures = parse_figures(filename)
    print(f"  Зчитано фігур: {len(figures)}")

    max_val, max_fig = find_max_figure(figures)
    if max_fig is None:
        print("  Жодної коректної фігури не знайдено.")
        return

    print(f"\n  Фігура з найбільшою мірою:")
    print(f"  {max_fig}")
    print(f"  Міра (площа/об'єм) = {max_val:.4f}")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))

    input_files = [
        os.path.join(script_dir, "input01.txt"),
        os.path.join(script_dir, "input02.txt"),
        os.path.join(script_dir, "input03.txt"),
    ]

    for f in input_files:
        process_file(f)
