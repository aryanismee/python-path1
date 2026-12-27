s = input("Enter a string: ")
cleaned = s.lower().replace(" ", "")
if cleaned == cleaned[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")