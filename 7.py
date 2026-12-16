import ast

line = input().strip()
split_idx = line.index('}') + 1

d1 = ast.literal_eval(line[:split_idx].strip())
d2 = ast.literal_eval(line[split_idx:].strip())

merged = d1.copy()
merged.update(d2)

print(merged)
