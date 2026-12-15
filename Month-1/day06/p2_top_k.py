def top_k_frequent(nums, k):
    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1
    ordered = sorted(counts, key=lambda n: counts[n], reverse = True)
    return ordered[:k]

print(top_k_frequent([4, 4, 4, 7, 7, 9], 2))   # [4, 7]
print(top_k_frequent([5], 1))                  # [5]