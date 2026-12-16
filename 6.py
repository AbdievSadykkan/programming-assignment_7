import ast

d = ast.literal_eval(input().strip())
inverted = {v: k for k, v in d.items()}

print(inverted)
