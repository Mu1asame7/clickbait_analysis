from app.filters.clickbait_filter import is_clickbait


def test_is_clickbait_true():
    video = {"title": "test", "ctr": 16, "retention_rate": 39}

    result = is_clickbait(video)

    assert result == True


def test_is_clickbait_ctr():
    video = {"title": "test", "ctr": 14, "retention_rate": 39}

    result = is_clickbait(video)

    assert result == False


def test_is_clickbait_retention_rate():
    video = {"title": "test", "ctr": 16, "retention_rate": 41}

    result = is_clickbait(video)

    assert result == False


def test_is_clickbait_eq():
    video = {"title": "test", "ctr": 15, "retention_rate": 40}

    result = is_clickbait(video)

    assert result == False
