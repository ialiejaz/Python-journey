# Given a positive integer n written as abcd... (a, b, c, d... being digits) and a positive integer p. 
# we want to find a positive integer k, if it exists, 
# such that the sum of the digits of n taken to the successive powers of p is equal to k * n.

def digit_power(n:int,p:int) -> int:
    total = sum(int(digit) ** (p + i) for i, digit in enumerate(str(n)))
    return total // n if total % 2 == 0 else -1

print(digit_power(695, 2))
print(digit_power(46288, 3))