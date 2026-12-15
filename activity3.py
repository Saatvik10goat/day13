def factorial(x):
    """This is a recursive function to find the factorial of an integer."""
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
print(factorial.__doc__)

print("factorial of 0 is:", factorial(0))
print("factorial of 1 is:", factorial(1))
print("factorial of 2 is:", factorial(2))
print("factorial of 3 is:", factorial(3))
print("factorial of 4 is:", factorial(4))
print("factorial of 5 is:", factorial(5))
print("factorial of 6 is:", factorial(6))
print("factorial of 7 is:", factorial(7))
print("factorial of 8 is:", factorial(8))
print("factorial of 9 is:", factorial(9))
print("factorial of 10 is:", factorial(10))