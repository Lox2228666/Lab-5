"""Лабораторная работа №5. Вариант 10."""

import re
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def task1():
    text = (BASE_DIR / "task1-ru.txt").read_text(encoding="utf-8-sig")

    # Слова перед точкой, десятичные и обыкновенные дроби.
    words = re.findall(r"\b[А-Яа-яЁёA-Za-z]+(?:[-‑][А-Яа-яЁёA-Za-z]+)*(?=\.)", text)
    fractions = re.findall(r"(?<![\w.,/])[+-]?\d+(?:[.,]\d+|/\d+)(?!\w|[.,/]\d)", text)

    print("Задание 1")
    print("Слова перед точкой:", ", ".join(words))
    print("Дробные числа:", ", ".join(fractions))


def task2():
    html = (BASE_DIR / "task2.html").read_text(encoding="utf-8-sig")
    pixels = re.findall(r"(?<![\w.])[+-]?(?:\d+(?:\.\d+)?|\.\d+)px\b", html, re.IGNORECASE)

    print("\nЗадание 2")
    print("Значения в пикселях:", ", ".join(pixels))


def task3():
    text = (BASE_DIR / "task3.txt").read_text(encoding="utf-8-sig")

    # Каждая запись состоит из пяти полей в случайном порядке.
    # Границы по пробельным символам исключают совпадения внутри других полей.
    ids = re.findall(r"(?<!\S)\d+(?!\S)", text)
    surnames = re.findall(r"(?<!\S)[A-Za-z]+(?:[-'][A-Za-z]+)*(?!\S)", text)
    emails = re.findall(r"(?<!\S)[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}(?!\S)", text)
    dates = re.findall(r"(?<!\S)\d{4}-\d{2}-\d{2}(?!\S)", text)
    sites = re.findall(r"(?<!\S)https?://\S+", text)

    if not len(ids) == len(surnames) == len(emails) == len(dates) == len(sites):
        raise ValueError("Количество полей разных типов не совпадает")

    rows = zip(ids, surnames, emails, dates, sites)

    with (BASE_DIR / "task3_result.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Фамилия", "Электронная почта", "Дата регистрации", "Сайт"])
        writer.writerows(rows)

    print("\nЗадание 3")
    print(f"Обработано записей: {len(ids)}")
    print("Результат сохранён в task3_result.csv")


if __name__ == "__main__":
    task1()
    task2()
    task3()
