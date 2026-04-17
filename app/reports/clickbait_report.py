from app.reports.base import Report
from app.reports.registry import ReportRegistry
from app.filters.clickbait_filter import filter_clickbait


class ClickbaitReport(Report):

    @property
    def name(self):
        return "clickbait"

    def filter(self, data):
        return filter_clickbait(data)

    def sort(self, data):
        return sorted(data, key=lambda x: x["ctr"], reverse=True)

    def columns(self):
        return ["title", "ctr", "retention_rate"]

    def prepare_display(self, data: list[dict]) -> list[dict]:
        cols = self.columns()
        return [{col: video[col] for col in cols} for video in data]


ReportRegistry.register("clickbait", ClickbaitReport)
