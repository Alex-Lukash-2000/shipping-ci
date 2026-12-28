__version__ = "1.1.0"


def _validate_distance(distance: int) -> None:
    """Проверяет корректность типа и диапазона расстояния."""
    if isinstance(distance, bool) or not isinstance(distance, int):
        raise TypeError("distance должен иметь тип int")
    if not (1 <= distance <= 2000):
        raise ValueError("distance должен быть в диапазоне от 1 до 2000 км")


def delivery_cost(
    weight: int | float,
    distance: int,
    express: bool = False,
) -> float:
    """Рассчитывает стоимость доставки груза.

    Args:
        weight: Масса груза в килограммах (от 0 не включительно до 30 включительно).
        distance: Расстояние доставки в километрах (от 1 до 2000 включительно).
        express: Признак экспресс-доставки (по умолчанию False).

    Returns:
        Итоговая стоимость доставки в рублях, округлённая до двух знаков после запятой.

    Raises:
        TypeError: Если передан неверный тип для weight, distance или express.
        ValueError: Если weight или distance выходят за допустимые границы.
    """
    if isinstance(weight, bool) or not isinstance(weight, (int, float)):
        raise TypeError("weight должен иметь тип int или float")
    if not (0 < weight <= 30):
        raise ValueError("weight должен быть больше 0 и не больше 30 кг")

    _validate_distance(distance)

    if not isinstance(express, bool):
        raise TypeError("express должен иметь тип bool")

    cost = 200 + weight * 35 + distance * 2
    if express:
        cost += 500
    return float(round(cost, 2))


def delivery_days(
    distance: int,
    express: bool = False,
) -> int:
    """Рассчитывает срок доставки в днях.

    Args:
        distance: Расстояние доставки в километрах (от 1 до 2000 включительно).
        express: Признак экспресс-доставки (по умолчанию False).

    Returns:
        Количество дней доставки (не менее 1 дня).

    Raises:
        TypeError: Если передан неверный тип для distance или express.
        ValueError: Если distance выходит за пределы от 1 до 2000 км.
    """
    _validate_distance(distance)

    if not isinstance(express, bool):
        raise TypeError("express должен иметь тип bool")

    if distance <= 100:
        days = 1
    elif distance <= 500:
        days = 3
    else:
        days = 7

    if express:
        days = max(1, days - 1)

    return days
