from tabulate import tabulate


def format_as_table(videos: list[dict], columns: list[str]) -> str:
    if not videos:
        return "Нет данных"

    table_data = []
    for video in videos:
        row = [video[col] for col in columns]
        table_data.append(row)

    return tabulate(table_data, headers=columns, floatfmt=".1f", tablefmt="grid")
