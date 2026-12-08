def count_numbers(data):
    mers = 0
    for item in data:
        if isinstance(item, list):
            mers = mers + count_numbers(item)
        elif isinstance(item, int):
            mers = mers + 1
    return mers
print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))
