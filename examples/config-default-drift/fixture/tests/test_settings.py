from app.settings import retries


def test_explicit_retry_budget():
    assert retries({"retries": 5}) == 5
