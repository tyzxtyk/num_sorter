def sort_builtin(numbers):
    return sorted(numbers)

def sort_bubble(numbers):
    arr = numbers[:]
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def sort_insertion(numbers):
    arr = numbers[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def sort_selection(numbers):
    arr = numbers[:]
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def sort_merge(numbers):
    if len(numbers) <= 1:
        return numbers
    mid = len(numbers) // 2
    left = sort_merge(numbers[:mid])
    right = sort_merge(numbers[mid:])
    return _merge(left, right)

def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def sort_quick(numbers):
    if len(numbers) <= 1:
        return numbers
    pivot = numbers[len(numbers) // 2]
    less = [x for x in numbers if x < pivot]
    equal = [x for x in numbers if x == pivot]
    greater = [x for x in numbers if x > pivot]
    return sort_quick(less) + equal + sort_quick(greater)

ALGORITHMS = {
    "builtin": sort_builtin,
    "bubble": sort_bubble,
    "insertion": sort_insertion,
    "selection": sort_selection,
    "merge": sort_merge,
    "quick": sort_quick,
}