from collections import Counter 


def FindAnagrams(s: str, p: str) -> list[int]:
    if len(p) > len(s):
        return ""
    window = Counter(s[: len(p)])
    target = Counter(p)
    indexes = []
    if window == target:
        indexes.append(0)
    for right in range(len(p), len(s)):
        window[s[right]] += 1 
        left = right - len(p)
        window[s[left]] -= 1 
        if window[s[left]] == 0:
            del window[s[left]]
        if window == target:
            indexes.append(left+1)
    return indexes


s = "abab"
p = "ab"
print(FindAnagrams(s, p)) # [0,1,2]