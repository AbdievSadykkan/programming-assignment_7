text = input().lower()
counts = {'vowels': 0, 'consonants': 0}
vowels = set("aeiou")

for char in text:
    if char.isalpha():
        if char in vowels:
            counts['vowels'] += 1
        else:
            counts['consonants'] += 1

print(counts)
