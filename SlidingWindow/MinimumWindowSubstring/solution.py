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
        windowMap[s[right]] += 1

        if  s[right] in targetWindow and windowMap[s[right]] == targetWindow[s[right]]:
            formed += 1

        while formed == required:
            if min_len > right - left + 1:
                min_len = right - left + 1
                start = left


            if s[left] in targetWindow and windowMap[s[left]] == targetWindow[s[left]]:
                formed -= 1

            windowMap[s[left]] -= 1
            left += 1

    if min_len != float("inf"):
        return s[start:start + min_len]

    return ""
        
print(minWindow(s="OUZODYXAZV", t="XYZ"))