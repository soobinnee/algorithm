# 백준 11399번 ATM

n = int(input())
arr = list(map(int,input().split()))
arr.sort()
answer = 0
for i in range(n):
    people = sum(arr[:i+1])
    answer += people
print(answer)