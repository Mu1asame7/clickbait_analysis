import csv
import os.path


def reader_file(file_path: str) -> list[dict]:
    """Прочитать файл и вернуть список словарей"""
    if not os.path.exists(file_path):
        return []

    result = []

    with open(file_path, "r", encoding="UTF-8") as file:
        reader = csv.DictReader(file)

        for row_num, row in enumerate(reader):
            try:
                if (
                    not row["title"].strip()
                    or not row["ctr"]
                    or not row["retention_rate"]
                ):
                    continue
                # Конвертируем значения из str во float
                video = {
                    "title": row["title"].strip(),
                    "ctr": float(row["ctr"]),
                    "retention_rate": float(row["retention_rate"]),
                }
                result.append(video)
            except ValueError:
                continue
            except KeyError:
                continue

    return result


def reader_all_files(file_paths: list[str]) -> list[dict]:
    """Прочитать все файлы и вернуть список словарей"""
    all_data = []

    for path in file_paths:
        data = reader_file(path)
        all_data.extend(data)

    return all_data
