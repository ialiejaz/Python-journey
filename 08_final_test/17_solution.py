# Write a function that takes a string of parentheses, and determines if the order of the parentheses is valid. 
# The function should return true if the string is valid, and false if it's invalid.

def valid_check(parenthesis: str) -> bool:
    balance = 0
    for ch in parenthesis:
        balance += 1 if ch == "(" else -1
        if balance < 0:
            return False
    return balance == 0

print(valid_check("((())))))))(((())))"))
print(valid_check("()"))