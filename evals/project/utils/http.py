import functools
import time


def retry(times=3, wait=0.5):
    def around(call):
        @functools.wraps(call)
        def again(*arguments, **options):
            for attempt in range(times):
                try:
                    return call(*arguments, **options)
                except ConnectionError:
                    if attempt == times - 1:
                        raise
                    time.sleep(wait * 2**attempt)

        return again

    return around
