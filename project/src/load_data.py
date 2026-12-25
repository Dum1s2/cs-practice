import csv


def load_vacancies(path):
    """Читает CSV с вакансиями и возвращает список словарей."""
    rows = []
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["salary_from"] = float(row["salary_from"])
            row["salary_to"] = float(row["salary_to"])
            rows.append(row)
    return rows
