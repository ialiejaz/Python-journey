def sum_all_num(arr):
    return (arr is not None
    and len(arr) > 2
    and (sum(arr) - min(arr) - max(arr)))

print(f" The sum of arr { 6, 2, 1, 8, 10 } is: {sum_all_num({ 6, 2, 1, 8, 10 })}")
print(f" The sum of arr { 1, 1, 11, 2, 3 }  is: {sum_all_num({ 1, 1, 11, 2, 3 })}")