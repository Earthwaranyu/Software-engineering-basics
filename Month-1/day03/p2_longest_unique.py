def longest_unique(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best

print(longest_unique("abcabcbb"))   # 3
print(longest_unique("bbbbb"))      # 1
print(longest_unique("pwwkew"))     # 3
print(longest_unique(""))           # 0  (loop runs 0 times)
