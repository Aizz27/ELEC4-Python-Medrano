def factorial(n):
    """n! = n x (n-1) x ... x 1"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    """Return the nth Fibonacci number (0, 1, 1, 2, 3, 5, ...)."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_digits(n):
    """Add all the digits of a number."""
    if n < 10:
        return n
    return (n % 10) + sum_digits(n // 10)

print(factorial(5), fibonacci(10), sum_digits(1234))