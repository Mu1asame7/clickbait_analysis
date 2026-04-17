from app.readers.reader_file import reader_file


def test_reader_file_not_exists():
    result = reader_file("test.csv")

    assert result == []


def test_reader_file_exists(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text(
        "title,ctr,retention_rate,views,likes,avg_watch_time\nЯ бросил IT и стал фермером,18.2,35,45200,1240,4.2",
        encoding="utf-8",
    )

    result = reader_file(csv_file)

    assert len(result) == 1

    video = result[0]
    assert "title" in video
    assert "ctr" in video
    assert "retention_rate" in video

    assert isinstance(video["ctr"], float)
    assert isinstance(video["retention_rate"], float)

    assert video["title"] == "Я бросил IT и стал фермером"
    assert video["ctr"] == 18.2
    assert video["retention_rate"] == 35.0

    assert "views" not in video
    assert "likes" not in video
    assert "avg_watch_time" not in video


def test_reader_file_invalid(tmp_path):
    csv_file = tmp_path / "test.csv"
    text = """title,ctr,retention_rate
    Нормальное видео,18.5,35
    Битое видео,abc,40
    ,20.0,30
    Пропущенная колонка,22.0
    Нормальное видео 2,19.0,38"""

    csv_file.write_text(text, encoding="utf-8")

    result = reader_file(csv_file)

    assert len(result) == 2
    assert (result[0]["ctr"] == 18.5) and (result[0]["retention_rate"] == 35.0)
    assert (
        (result[1]["title"] == "Нормальное видео 2")
        and (result[1]["ctr"] == 19.0)
        and (result[1]["retention_rate"] == 38.0)
    )
