n = int(input())
scores = {}

for _ in range(n):
    key, val = input().split()
    scores[key] = int(val)

print(scores)
print(max(scores, key=scores.get))
