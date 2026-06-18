def linearsearch():
    arr = [1, 2, 3, 4, 5]
    target = 3

    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1

result = linearsearch()

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")