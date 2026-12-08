# You are given an array(list) strarr of strings and an integer k. 
# Your task is to return the first longest string consisting of k consecutive strings taken in the array.

def longest_string(star: list[str],k:int) -> str:
    n = len(star)
    if n == 0 or k <= 0 or k > n:
        return ""
    output = ""
    for i in range(n - k + 1):
        cand = "".join(star[i:i + k])
        if len(cand) > len(output):
            output = cand
            
    return output
    
star = ["tree", "foling", "trashy", "blue", "abcdef", "uvwxyz"]
print(longest_string(star,2))    