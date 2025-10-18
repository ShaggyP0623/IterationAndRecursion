#Almalik El-Amin
#CIS261
#IterationAndRecursion
# Part 1: Iterative Factorial Function
def iterative_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Part 2: Recursive Factorial Function
def recursive_factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * recursive_factorial(n - 1)

# Part 3: Test numbers and print results
test_numbers = [0, 1, 3, 5, 7]

print("Iterative Factorial Results:")
for number in test_numbers:
    print(f"{number}! = {iterative_factorial(number)}")

print("\nRecursive Factorial Results:")
for number in test_numbers:
    print(f"{number}! = {recursive_factorial(number)}")
