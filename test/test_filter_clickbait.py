from app.filters.clickbait_filter import filter_clickbait


def test_filter_clickbait():
    all_videos = [
        {"title": "test", "ctr": 16, "retention_rate": 39},
        {"title": "test", "ctr": 14, "retention_rate": 39},
        {"title": "test", "ctr": 16, "retention_rate": 41},
        {"title": "test", "ctr": 15, "retention_rate": 40},
    ]

    result = filter_clickbait(all_videos)

    assert len(result) == 1
    assert result[0]["ctr"] == 16
    assert result[0]["retention_rate"] == 39


def test_filter_clickbait_empty():
    all_videos = []

    result = filter_clickbait(all_videos)

    assert not result
