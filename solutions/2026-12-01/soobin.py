# swea 5356번 의석이의 세로로 말해요

T = int(input())

for tc in range(1,T+1):
  arr = []
  for _ in range(5):
    arr.append(input())
  answer = ''

  for j in range(15):
    for i in range(5):
      if j < len(arr[i]):
        answer += arr[i][j]
  print(f"#{tc} {answer}")