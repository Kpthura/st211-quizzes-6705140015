def is_even(n):
    return n % 2 == 0 # True if n is divisible by 2
def factorial(n):
    if n < 0:
        raise ValueError("Negative not allowed")
    result = 1                #012345
    for i in range(2, n + 1): 
        result *= i           #1,2,6,24,120,720
    return result
