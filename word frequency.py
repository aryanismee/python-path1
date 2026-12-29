text = "confidence is nothing but absence of self doubt"
freq = {}
for w in text.split():
    freq[w] = freq.get(w, 0) + 1
print(freq)

nums = [5, 1, 5, 9, 1, 3]
uniq = []
for n in nums:
    if n not in uniq:
        uniq.append(n)
print(uniq)