def fib_recursive(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memoized(n: int, memo: dict = None) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memoized(n - 1, memo) + fib_memoized(n - 2, memo)
    return memo[n]


def fib_iterative(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fib_generator(limit: int):
    if limit < 0:
        raise ValueError("limit must be >= 0")
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b


def fib_sequence(n: int) -> list[int]:
    if n < 0:
        raise ValueError("n must be >= 0")
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result
