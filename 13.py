import sys

scores = {}
for line in sys.stdin:
    parts = line.split()
    if len(parts) == 2:
        scores[parts[0]] = int(parts[1])

print(scores)
for name, score in scores.items():
    status = "Pass" if score >= 60 else "Fail"
    print(f"{name}: {status}")
