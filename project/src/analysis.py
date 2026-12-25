import matplotlib.pyplot as plt
import numpy as np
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


def count_by_group(rows, key):
    """Считает количество строк в каждой группе."""
    counts = {}
    for row in rows:
        name = row[key]
        counts[name] = counts.get(name, 0) + 1
    return counts


def average_by_group(rows, key):
    """Считает среднюю зарплату по вилке для каждой группы."""
    groups = {}
    for row in rows:
        name = row[key]
        if name not in groups:
            groups[name] = []
        groups[name].append(get_avg_salary(row))

    result = {}
    for name in groups:
        result[name] = calc_mean(groups[name])
    return result


def average_by_month(rows):
    """Считает среднюю зарплату по вилке по месяцам (YYYY-MM)."""
    groups = {}
    for row in rows:
        month = row["date"][:7]
        if month not in groups:
            groups[month] = []
        groups[month].append(get_avg_salary(row))

    result = {}
    for month in sorted(groups):
        result[month] = calc_mean(groups[month])
    return result


def count_by_month(rows):
    """Считает количество вакансий по месяцам."""
    counts = {}
    for row in rows:
        month = row["date"][:7]
        counts[month] = counts.get(month, 0) + 1
    return counts


def find_max_group(values_by_group):
    """Находит группу с наибольшим значением."""
    best_name = ""
    best_value = -1.0
    for name in values_by_group:
        if values_by_group[name] > best_value:
            best_name = name
            best_value = values_by_group[name]
    return best_name, best_value


def format_rub(value):
    return f"{value:,.0f} руб.".replace(",", " ")


def save_answers(lines, path):
    """Записывает строки с результатами в текстовый файл."""
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


def run_numpy_block(rows):
    """Выполняет простые расчёты и срез таблицы в NumPy."""
    values = np.array([get_avg_salary(row) for row in rows])
    print("\n--- NumPy ---")
    print(values.shape)
    print(values.mean(), values.max())
    above_average = values[values > values.mean()]
    print(len(above_average))

    table = np.array([[row["salary_from"], row["salary_to"]] for row in rows])
    print(table.shape)
    print(table[:3, :2])


def plot_by_date(rows):
    """Строит линейный график средней зарплаты по датам публикации."""
    daily_means = average_by_group(rows, "date")
    dates = sorted(daily_means)
    values = [daily_means[day] for day in dates]

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(dates, values, marker="o", linewidth=1.8, markersize=4)
    ax.set_title("Средняя зарплата по датам публикации")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Средняя зарплата, руб.")
    ax.tick_params(axis="x", rotation=45)
    step = max(1, len(dates) // 10)
    ax.set_xticks(range(0, len(dates), step))
    ax.set_xticklabels([dates[i][5:] for i in range(0, len(dates), step)])
    ax.grid(True, alpha=0.3)
    fig.savefig("charts/by_date.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_by_experience(rows):
    """Строит столбчатую диаграмму средней зарплаты по опыту работы."""
    exp_means = average_by_group(rows, "experience")
    order = ["Нет опыта", "От 1 года до 3 лет", "От 3 до 6 лет", "Более 6 лет"]
    categories = [name for name in order if name in exp_means]
    values = [exp_means[name] for name in categories]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(categories, values)
    ax.set_title("Средняя зарплата по опыту работы")
    ax.set_xlabel("Опыт работы")
    ax.set_ylabel("Средняя зарплата, руб.")
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.3)
    fig.savefig("charts/by_experience.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_salary_hist(rows):
    """Строит гистограмму распределения средней зарплаты по вилке."""
    values = [get_avg_salary(row) for row in rows]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(values, bins=30, edgecolor="white")
    ax.set_title("Распределение средней зарплаты по вилке")
    ax.set_xlabel("Средняя зарплата, руб.")
    ax.set_ylabel("Количество вакансий")
    ax.grid(axis="y", alpha=0.3)
    fig.savefig("charts/salary_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_salary_scatter(rows):
    """Строит точечный график: нижняя vs верхняя граница зарплаты."""
    salary_from = [row["salary_from"] for row in rows]
    salary_to = [row["salary_to"] for row in rows]

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(salary_from, salary_to, alpha=0.3, s=12)
    ax.set_title("Нижняя и верхняя границы зарплаты")
    ax.set_xlabel("Зарплата от (salary_from), руб.")
    ax.set_ylabel("Зарплата до (salary_to), руб.")
    ax.grid(True, alpha=0.3)
    fig.savefig("charts/salary_scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    rows = load_vacancies("data/source.csv")

    salary_from_list = [row["salary_from"] for row in rows]
    avg_salaries = [get_avg_salary(row) for row in rows]

    total_from = calc_sum(salary_from_list)
    mean_from = calc_mean(salary_from_list)
    mean_avg_salary = calc_mean(avg_salaries)

    exp_means = average_by_group(rows, "experience")
    exp_counts = count_by_group(rows, "experience")
    top_exp_name, top_exp_value = find_max_group(exp_means)

    city_means = average_by_group(rows, "city")
    city_counts = count_by_group(rows, "city")

    month_means = average_by_month(rows)
    month_counts = count_by_month(rows)

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Сумма salary_from: {format_rub(total_from)}",
        f"Среднее salary_from: {format_rub(mean_from)}",
        f"Категория опыта с самой высокой средней зарплатой: {top_exp_name} ({format_rub(top_exp_value)})",
        "",
        "Средняя зарплата по опыту:",
    ]

    for name in exp_means:
        lines.append(f"  {name}: {format_rub(exp_means[name])} ({exp_counts[name]} вакансий)")

    lines.append("")
    lines.append("Средняя зарплата по месяцам:")
    for month in month_means:
        lines.append(f"  {month}: {format_rub(month_means[month])} ({month_counts[month]} вакансий)")

    lines.append("")
    lines.append("Сравнение двух городов:")
    lines.append(
        f"  Москва: {format_rub(city_means['Москва'])} ({city_counts['Москва']} вакансий)"
    )
    lines.append(
        f"  Санкт-Петербург: {format_rub(city_means['Санкт-Петербург'])} ({city_counts['Санкт-Петербург']} вакансий)"
    )
    diff = city_means["Москва"] - city_means["Санкт-Петербург"]
    lines.append(f"  Разница (Москва - СПб): {format_rub(diff)}")
    lines.append("")
    lines.append(f"Средняя зарплата по вилке (salary_from + salary_to) / 2: {format_rub(mean_avg_salary)}")

    for line in lines:
        print(line)

    save_answers(lines, "results/answers.txt")
    run_numpy_block(rows)
    plot_by_date(rows)
    plot_by_experience(rows)
    plot_salary_hist(rows)
    plot_salary_scatter(rows)


if __name__ == "__main__":
    main()
