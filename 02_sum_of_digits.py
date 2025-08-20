def sum_of_digits(n):
    return sum(int(digit) for digit in str(n))

# Example run
print("Sum of digits (1234):", sum_of_digits(1234))
