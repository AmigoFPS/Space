"""Вес тела на планетах Солнечной системы."""

GRAVITY = {
    "Меркурий": 3.7,
    "Венера": 8.87,
    "Земля": 9.81,
    "Марс": 3.71,
    "Юпитер": 24.79,
    "Сатурн": 10.44,
    "Уран": 8.69,
    "Нептун": 11.15,
}


def weight(mass_kg, planet):
    """Вернуть вес в ньютонах для массы mass_kg."""
    return mass_kg * GRAVITY[planet]


if __name__ == "__main__":
    mass = 70
    print(f"Масса {mass} кг")
    for name in GRAVITY:
        print(f"{name:<10}{weight(mass, name):8.1f} Н")
