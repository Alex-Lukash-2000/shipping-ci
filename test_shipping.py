import pytest
from shipping import delivery_cost, delivery_days


@pytest.mark.parametrize(
    "weight, distance, express, expected",
    [
        (0.01, 1, False, 202.35),    # 1. Нижние границы, округление
        (30, 2000, True, 5750.0),    # 2. Верхние границы + экспресс
        (1.333, 1, False, 248.66),   # 3. Округление до 2 знаков
    ],
)
def test_delivery_cost_valid(weight, distance, express, expected):
    assert delivery_cost(weight, distance, express) == expected


@pytest.mark.parametrize(
    "weight, distance",
    [
        (0, 100),       # 4. Вес на нижней невалидной границе
        (30.01, 100),   # 5. Вес сразу за верхней границей
        (5, 0),         # 6. Дистанция перед нижней границей
    ],
)
def test_delivery_cost_out_of_range(weight, distance):
    with pytest.raises(ValueError):
        delivery_cost(weight, distance)


def test_delivery_days_out_of_range():
    # 7. Дистанция за верхней границей
    with pytest.raises(ValueError):
        delivery_days(2001)


@pytest.mark.parametrize(
    "weight, distance, express",
    [
        ("10", 100, False),    # 8. Неверный тип weight
        (5, 100, "True"),      # 10. Неверный тип express
    ],
)
def test_delivery_cost_invalid_types(weight, distance, express):
    with pytest.raises(TypeError):
        delivery_cost(weight, distance, express)


def test_delivery_days_invalid_type():
    # 9. Нецелый тип distance
    with pytest.raises(TypeError):
        delivery_days(50.5)


@pytest.mark.parametrize(
    "distance, express, expected",
    [
        (100, False, 1),   # 11. Верхняя граница диапазона 1–100 км
        (500, True, 2),    # 12. Верхняя граница 101–500 км + экспресс
    ],
)
def test_delivery_days_boundaries_and_express(distance, express, expected):
    assert delivery_days(distance, express) == expected
