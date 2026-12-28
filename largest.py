nums = [14, 3, 27, 14, 8, 27, 5, 14]

if not nums:
    largest = None
else:
    largest = nums[0]
    for n in nums[1:]:
        if n > largest:
            largest = n

print("Largest:", largest)