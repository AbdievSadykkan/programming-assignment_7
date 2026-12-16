s1, s2 = input().split()

def get_counts(s):
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    return counts

if get_counts(s1) == get_counts(s2):
    print("Anagram")
else:
    print("Not Anagram")
