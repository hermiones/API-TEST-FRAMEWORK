import time
import functools
import logging

def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempts += 1
                    logging.warning(f"Attempt {attempts} failed: {e}")
                    if attempts == max_attempts:
                        logging.error(f"All {max_attempts} attempts failed.")
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator
