def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Example run
print("Prime(7):", is_prime(7))
print("Prime(10):", is_prime(10))
