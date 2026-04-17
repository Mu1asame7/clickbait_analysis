def is_clickbait(video: dict) -> bool:

    return (video["ctr"] > 15) and (video["retention_rate"] < 40)


def filter_clickbait(videos: list[dict]) -> list[dict]:

    return [video for video in videos if is_clickbait(video)]
