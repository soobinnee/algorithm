# swea 2001번 파리 퇴치

T = int(input())
for tc in range(1,T+1):
  n,m = map(int,input().split())
  arr = []
  for _ in range(n):
    row = list(map(int,input().split()))
    arr.append(row)

  answer = 0

  for i in range(n - m + 1):
      for j in range(n - m + 1):
          total = 0  # 파리채를 새 위치에 놓을 때마다 초기화

          for r in range(i, i + m):
              for c in range(j, j + m):
                  total += arr[r][c]

          answer = max(answer, total)

  print(f"#{tc} {answer}")