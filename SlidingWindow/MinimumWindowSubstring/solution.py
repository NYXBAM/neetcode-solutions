from collections import Counter


def minWindow(s: str, t: str) -> str: 
    targetWindow = Counter(t)
    windowMap = Counter()
    required = len(targetWindow)
    formed = 0

    min_len = float("inf")
    start = 0
    left = 0

    for right in range(len(s)):
        char = s[right]
        windowMap[char] += 1

        if char in targetWindow and windowMap[char] == targetWindow[char]:
            formed += 1

        while formed == required:
            if min_len > right - left + 1:
                min_len = right - left + 1
                start = left

            left_char = s[left]

            if left_char in targetWindow and windowMap[left_char] == targetWindow[left_char]:
                formed -= 1

            windowMap[left_char] -= 1
            left += 1

    if min_len != float("inf"):
        return s[start:start + min_len]

    return ""
        
print(minWindow(s="OUZODYXAZV", t="XYZ"))