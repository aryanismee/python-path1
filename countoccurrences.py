nums = [14, 3, 27, 14, 8, 27, 5, 14]
target = 14

count = 0
for n in nums:
    if n == target:
        count += 1

print(f"{target} appears {count} times")