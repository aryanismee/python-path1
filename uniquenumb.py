nums = [73, 8, 412, 73, 19, 8, 506, 8, 91, 412, 3]

unique = []
for n in nums:
    if n not in unique:
        unique.append(n)

print(unique)