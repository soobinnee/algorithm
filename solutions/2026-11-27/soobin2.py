# 백준 2231번 분해합

n = int(input())
answer = 0 

for i in range(1,n):
    total = i
    for num in str(i):
        total += int(num)
    if total == n:
        answer = i
        break
print(answer)