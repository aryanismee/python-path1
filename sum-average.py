nums = [14, 3, 27, 14, 8, 27, 5, 14]

total = 0
for n in nums:
    total += n

avg = total / len(nums) if nums else 0.0

print("Sum:", total)
print(f"Average: {avg:.2f}")
