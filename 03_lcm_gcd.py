def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return abs(a*b) // gcd(a, b)

# Example run
print("GCD(12, 18):", gcd(12, 18))
print("LCM(12, 18):", lcm(12, 18))
