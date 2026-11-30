
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


number = int(input("Enter a number to find the factorial: "))

answer = factorial(number)

print("The factorial is:", answer)