# 백준 11047번 동전 0

n, k = map(int,input().split())
arr = []
for _ in range(n):
  arr.append(int(input()))
cnt = 0
for i in range(n-1,-1,-1):
  if arr[i] > k:
    pass
  else:
    cnt += (k//arr[i])
    k %= arr[i]
print(cnt)
    