words = input().split()
num_map = {
    'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
    'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9
}

total = 0
for word in words:
    if word in num_map:
        total += num_map[word]

print(total)
