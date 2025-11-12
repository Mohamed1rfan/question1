def find_median_sorted_arrays(arr1, arr2):
    if len(arr1) == 0 and len(arr2) == 0:
        return 0.0

    if len(arr1) == 0:
        n = len(arr2)
        if n % 2 == 0:
            return (arr2[int(n/2) - 1] + arr2[int(n/2)]) / 2.0
        else:
            return float(arr2[int(n/2)])

    if len(arr2) == 0:
        n = len(arr1)
        if n % 2 == 0:
            return (arr1[int(n/2) - 1] + arr1[int(n/2)]) / 2.0
        else:
            return float(arr1[int(n/2)])

    if len(arr1) > len(arr2):
        temp = arr1
        arr1 = arr2
        arr2 = temp

    m = len(arr1)
    n = len(arr2)
    total_len = m + n
    half = (total_len + 1) // 2
    left = 0
    right = m

    while left <= right:
        i = (left + right) // 2
        j = half - i

        if i > 0:
            left1 = arr1[i - 1]
        else:
            left1 = float('-inf')

        if i < m:
            right1 = arr1[i]
        else:
            right1 = float('inf')

        if j > 0:
            left2 = arr2[j - 1]
        else:
            left2 = float('-inf')

        if j < n:
            right2 = arr2[j]
        else:
            right2 = float('inf')

        if left1 <= right2 and left2 <= right1:
            if total_len % 2 == 0:
                return (max(left1, left2) + min(right1, right2)) / 2.0
            else:
                return float(max(left1, left2))
        elif left1 > right2:
            right = i - 1
        else:
            left = i + 1

    return 0.0


print("Enter the elements for first sorted array (separated by spaces):")
arr1_input = input()
if arr1_input.strip() == "":
    arr1 = []
else:
    arr1 = list(map(int, arr1_input.split()))

print("Enter the elements for second sorted array (separated by spaces):")
arr2_input = input()
if arr2_input.strip() == "":
    arr2 = []
else:
    arr2 = list(map(int, arr2_input.split()))

median = find_median_sorted_arrays(arr1, arr2)
print("The median is:", median)
