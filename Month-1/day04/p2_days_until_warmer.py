def days_until_warmer(temps):
    answer = [0] * len(temps)
    stack = []
    for i in range(len(temps)):
        while stack and temps[i] > temps[stack[-1]]:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer

print(days_until_warmer([30, 32, 31, 29, 33, 30]))  # [1, 3, 2, 1, 0, 0]
print(days_until_warmer([30, 40, 50]))              # [1, 1, 0]
print(days_until_warmer([50, 40, 30]))              # [0, 0, 0]
