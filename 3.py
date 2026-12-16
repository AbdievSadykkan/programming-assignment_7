text = input().strip()
counts = {}

for char in text:
    counts[char] = counts.get(char, 0) + 1

most_frequent = max(counts, key=counts.get)
print(most_frequent)
