import random

from utils.http import retry


@retry(times=2, wait=0)
def sync(send):
    if random.random() < 0.1:
        raise ConnectionError("busy")
    return send()
