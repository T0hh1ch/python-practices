"""Расчёты для прямоугольника и движения по маршруту."""


def area(a: float, b: float) -> float:
    """Вычисляет площадь прямоугольника.

    @param a: Длина в метрах.
    @param b: Ширина в метрах.
    @return: Площадь в квадратных метрах.
    @raise ValueError: Хотя бы одна сторона неположительна.
    """
    if a <= 0 or b <= 0:
        raise ValueError("Стороны должны быть положительными")
    return a * b


def perimeter(a: float, b: float) -> float:
    """Вычисляет периметр прямоугольника.

    @param a: Длина в метрах.
    @param b: Ширина в метрах.
    @return: Периметр в метрах.
    @raise ValueError: Хотя бы одна сторона неположительна.
    """
    if a <= 0 or b <= 0:
        raise ValueError("Стороны должны быть положительными")
    return 2 * (a + b)


def speed(km: float, hours: float) -> float:
    """Вычисляет среднюю скорость за время пути.

    @param km: Пройденное расстояние в километрах.
    @param hours: Время в часах.
    @return: Средняя скорость в км/ч.
    @raise ValueError: Путь отрицателен или время неположительно.
    """
    if km < 0 or hours <= 0:
        raise ValueError("Проверьте расстояние и время")
    return km / hours
