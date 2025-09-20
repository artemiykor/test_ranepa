def my_factorial(n):
    if n < 0:
        raise ValueError("not expected negative values")
    result = 1
    for i in range(1, n + 1):
        result *= i
    print(result)

n = int(input())
my_factorial(n)
