n = int(input())
records = {}

for _ in range(n):
    student_id, name, major, gpa = input().split()
    records[student_id] = [name, major, float(gpa)]

for student_id, info in records.items():
    print(f"{student_id}: {info}")
