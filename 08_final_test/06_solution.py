def positive_sum(arr):
    return sum(filter(lambda x: x > 0, arr))

print(positive_sum([1, -4, 7, 12]))