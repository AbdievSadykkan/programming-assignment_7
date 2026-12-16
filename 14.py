n = int(input())
data = {}

for _ in range(n):
    parts = input().split(maxsplit=1)
    key = parts[0]
    if len(parts) == 1:
        val = ''
    elif parts[1] == 'NONE':
        val = None
    else:
        val = parts[1]
    data[key] = val

print(data)

cleaned = {k: v for k, v in data.items() if v is not None and v != ''}
print(cleaned)
