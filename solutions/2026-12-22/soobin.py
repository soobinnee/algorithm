# swea 2817번 부분 수열의 합

def dfs(idx, total):
    global answer

    if total > k:
        return

    if idx == n:
        if total == k:
            answer += 1
        return

    dfs(idx + 1, total + a[idx])

    dfs(idx + 1, total)


T = int(input())

for tc in range(1, T + 1):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    answer = 0
    dfs(0, 0)

    print(f"#{tc} {answer}")