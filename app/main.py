from argparse import ArgumentParser
from app.readers.reader_file import reader_all_files
from app.reports.clickbait_report import ClickbaitReport
from app.reports.registry import ReportRegistry
from app.tabulate.table_formatter import format_as_table


def parser_args():

    parser = ArgumentParser()
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
    )
    parser.add_argument(
        "--report",
        type=str,
        required=True,
    )
    return parser.parse_args()


def main():
    """Основная функция"""
    args = parser_args()

    all_videos = reader_all_files(args.files)

    if not all_videos:
        return

    try:
        report_class = ReportRegistry.get(args.report)
        report = report_class()
    except ValueError as e:
        print(e)
        return

    filtered_data = report.filter(all_videos)
    sorted_data = report.sort(filtered_data)
    display_data = report.prepare_display(sorted_data)
    columns = report.columns()

    if not display_data:
        return

    table = format_as_table(display_data, columns)
    print(table)


if __name__ == "__main__":
    main()
