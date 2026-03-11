def factorial_1(n):
    if n < 0:
        raise ValueError("n has to be non-negative")
    fact = 1
    for i in range(n, 0, -1):
        fact = fact * i
    return fact

class FactorialValueException(Exception):
    def __init__(self, value):
        self._value = value

    def __str__(self):
        return f"{self._value} is not a non negative integer"

def factorial_2(n):
    if n < 0:
        raise FactorialValueException(n)
    fact = 1
    for i in range(n, 0, -1):
        fact = fact * i
    return fact