# 백준 1931번 회의실 배정

n = int(input())

meetings = []

for _ in range(n):
    start, end = map(int, input().split())
    meetings.append((start, end))

meetings.sort(key=lambda meeting: (meeting[1],meeting[0]))

result = 0
last_end = 0

for start, end in meetings:
    if start >= last_end:
        result += 1
        last_end = end
    else:
        pass

print(result)