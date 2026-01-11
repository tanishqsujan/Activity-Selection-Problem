def partition(arr, low, high, pivot):
    
    i = low
    for j in range(low, high):
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
        elif arr[j] == pivot:
            arr[j], arr[high] = arr[high], arr[j]
            j -= 1

    arr[i], arr[high] = arr[high], arr[i]
    return i


def match_pairs(nuts, bolts, low, high):
    if low < high:
        pivot_index = partition(nuts, low, high, bolts[high])

        partition(bolts, low, high, nuts[pivot_index])

        match_pairs(nuts, bolts, low, pivot_index - 1)
        match_pairs(nuts, bolts, pivot_index + 1, high)


nuts = ['a', '1', 'B', '0', 'd', 'T', '7']
bolts = ['0', '7', 'a', 'T', '1', 'B', 'd']

match_pairs(nuts, bolts, 0, len(nuts) - 1)

print("\nAfter matching:")
print("Nuts: ", nuts)
print("Bolts:", bolts)