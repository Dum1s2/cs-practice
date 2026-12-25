from load_data import load_vacancies


def calc_sum(values):
    """Считает сумму чисел в списке."""
    total = 0.0
    for value in values:
        total += value
    return total


def calc_mean(values):
    """Считает среднее арифметическое."""
    if len(values) == 0:
        return 0.0
    return calc_sum(values) / len(values)


def get_avg_salary(row):
    """Вычисляет середину зарплатной вилки (поля нет в CSV)."""
    return (row["salary_from"] + row["salary_to"]) / 2


def save_answers(lines, path):
    """Записывает строки с результатами в текстовый файл."""
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


def main():
    rows = load_vacancies("data/source.csv")

    salary_from_list = [row["salary_from"] for row in rows]
    avg_salaries = [get_avg_salary(row) for row in rows]

    total_from = calc_sum(salary_from_list)
    mean_from = calc_mean(salary_from_list)
    mean_avg_salary = calc_mean(avg_salaries)

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Сумма salary_from: {total_from:,.0f} руб.".replace(",", " "),
        f"Среднее salary_from: {mean_from:,.0f} руб.".replace(",", " "),
        f"Средняя зарплата по вилке (from+to)/2: {mean_avg_salary:,.0f} руб.".replace(",", " "),
    ]

    for line in lines:
        print(line)

    save_answers(lines, "results/answers.txt")


if __name__ == "__main__":
    main()
