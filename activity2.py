def cube(x):
    """Return the cube of x."""
    return x ** 3
def by_three(x):
    if x % 3 == 0:
        return cube(x)
    else:
        return False
print(cube.__doc__)

print(by_three(21))
print(by_three(22))