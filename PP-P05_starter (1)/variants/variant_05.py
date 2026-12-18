
"""Задача 5. Розбір вкладеного JSON.

Правила: student.md, розділ «Опис задач», задача 5.
Відкриті тести: pytest tests/test_variant_05.py
"""

import requests  # noqa: F401

HEADERS = {"Accept": "application/json", "User-Agent": "pp-p05-student"}


def nested_stats(base_url: str, resource: str, item_id: int, list_field: str, value_field: str) -> dict:
    """Розбирає вкладений список з JSON запису й рахує підсумок."""
    url = f"{base_url}/api/v1/{resource}/{item_id}"
    response = requests.get(url, headers=HEADERS, timeout=5)

    # Код стану перевіряємо явно: 404 сам по собі виняток не викликає
    if response.status_code == 404:
        raise ValueError(f"Запис {item_id} не знайдено")
    if response.status_code != 200:
        raise RuntimeError(f"Помилка API: {response.status_code}")

    data = response.json()
    items = data.get(list_field) if isinstance(data, dict) else None
    if not isinstance(items, list):
        raise ValueError(f"Немає списку: {list_field}")

    # Збираємо лише придатні числа (bool не підходить, бо True це різновид int)
    numbers = []
    for item in items:
        value = item.get(value_field) if isinstance(item, dict) else None
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            numbers.append(value)

    skipped = len(items) - len(numbers)

    if not numbers:
        return {"count": 0, "min": None, "max": None, "mean": None, "skipped": skipped}

    return {
        "count": len(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "mean": round(sum(numbers) / len(numbers), 2),
        "skipped": skipped,
    }