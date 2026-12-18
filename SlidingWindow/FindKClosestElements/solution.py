def findClosestElements(arr: list[int], k: int, x: int) -> list[int]:
    left = 0
    right = k
    while right < len(arr):
        if abs(arr[left] - x) > abs(arr[right] - x) or arr[left] == arr[right]:
            left += 1
            right += 1
        else:
            break
    return arr[left:right]


def findClosestElementsBinary(arr: list[int], k: int, x: int) -> list[int]:
    left = 0
    right = len(arr) - k
    while left < right:
        mid = (left + right) // 2
        if abs(arr[mid] - x) > abs(arr[mid + k] - x) or arr[left] == arr[right]:
            left = mid + 1
        else:
            right = mid
    return arr[left : left + k]


print(findClosestElements([2, 4, 5, 8], k=2, x=6))
