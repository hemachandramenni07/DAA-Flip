"""Review 2. Sort effect first and cost second, then locate a group."""


def merge_sort(rows):
    """Recursively merge two sorted halves, preferring the left on ties."""
    if len(rows) < 2:
        return rows
    mid = len(rows)//2
    left, right = merge_sort(rows[:mid]), merge_sort(rows[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][:2] <= right[j][:2]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def cheapest(rows, target):
    """Find the first equal effect by lower-bound binary search."""
    low, high = 0, len(rows)
    while low < high:
        mid = (low+high)//2
        if rows[mid][0] < target:
            low = mid+1
        else:
            high = mid
    if low < len(rows) and rows[low][0] == target:
        return rows[low]
    return None
