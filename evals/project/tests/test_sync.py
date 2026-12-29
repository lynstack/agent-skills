from utils.sync import sync


def test_sync_retries():
    assert sync(lambda: "done") == "done"
