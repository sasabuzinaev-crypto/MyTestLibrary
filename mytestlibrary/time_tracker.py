"""Lightweight execution time tracker decorator."""
import time
from functools import wraps
from typing import Callable, TypeVar, Any

T = TypeVar("T")


def track_time(func: Callable[..., T]) -> Callable[..., T]:
    """Measure and print how long ``func`` takes to run.

    Example:
        @track_time
        def slow():
            ...
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        start = time.perf_counter()
        result: T = func(*args, **kwargs)
        duration_ms = (time.perf_counter() - start) * 1000
        print(f"{func.__name__} took {duration_ms:.3f} ms")
        return result

    return wrapper
