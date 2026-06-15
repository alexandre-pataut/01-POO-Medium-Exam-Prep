import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.2f}s")
        return result
    return wrapper


def retry(n: int, exceptions: tuple = (Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for _ in range(n):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exc = e
            raise last_exc
        return wrapper
    return decorator


def memoize(func):
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper


def validate_args(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        hints = func.__annotations__
        import inspect
        params = list(inspect.signature(func).parameters.keys())
        for i, (arg, param_name) in enumerate(zip(args, params)):
            if param_name in hints:
                expected = hints[param_name]
                if not isinstance(arg, expected):
                    raise TypeError(
                        f"argument '{param_name}' expected {expected.__name__}, "
                        f"got {type(arg).__name__}"
                    )
        for key, val in kwargs.items():
            if key in hints:
                expected = hints[key]
                if not isinstance(val, expected):
                    raise TypeError(
                        f"argument '{key}' expected {expected.__name__}, "
                        f"got {type(val).__name__}"
                    )
        return func(*args, **kwargs)
    return wrapper
