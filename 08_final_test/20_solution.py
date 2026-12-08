def grid(n:int, m:int) -> list[list[int]]:
    if n <= 0 or m <= 0:
        return[]
    return [[min(r + 1,n - r,c + 1, m - c) for c in range(m)] for r in range(n)]

for row in grid(9, 10):
    print(row)