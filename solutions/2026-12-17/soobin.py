# 백준 14501번 퇴사
# dfs 재귀 함수 사용 -> 건너뛰는 경우, 상담하는 경우 나눠서

n = int(input())
arr = []
for _ in range(n):
    t, p = map(int,input().split())
    arr.append((t,p))

answer = 0

def dfs(day, total):
    global answer

    if day == n :
        answer = max(answer,total)
        return
    
    t, p = arr[day]

    dfs(day+1, total)

    if day + t <= n:
        dfs(day+t, total+p)

dfs(0,0)
print(answer)