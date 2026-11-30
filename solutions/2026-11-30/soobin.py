# 백준 1018번 체스판 다시 칠하기

n, m = map(int, input().split())
arr = []

for _ in range(n):
    arr.append(input())

answer = 64

for i in range(n - 7):
    for j in range(m - 7):
        white = 0
        black = 0

        for r in range(i, i + 8):
            for c in range(j, j + 8):
                if (r+c) % 2 == 0:
                    if arr[r][c] != 'W':
                        white += 1
                    if arr[r][c] != 'B':
                        black += 1
                else:
                  if arr[r][c] != 'B':
                      white += 1
                  if arr[r][c] != 'W':
                    black += 1
        answer = min(answer, white, black)

print(answer)