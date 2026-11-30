# using recursive functions, write a program to print first 10 fibonnaci series

def fib(n):
    if n < 2: 
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(10)])
