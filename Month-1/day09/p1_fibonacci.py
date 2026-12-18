def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(2), fibonacci(3), fibonacci(4))   # 1 2 3
print(fibonacci(10))                  # 55