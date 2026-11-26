# 2884
# 조건 분기를 h가 0인경우와 아닌경우, 그 안에서 M이 45보다 작은 경우로 나눠서 품
H, M = map(int, input().split())

if H==0:
  if M < 45:
    H = 23
    M = 60 + (M - 45)
    print(H, M)
  else:
    M = M - 45
    print(H, M)
else:
  if M < 45:
    H = H - 1
    M = 60 + (M - 45)
    print(H, M)
  else:
     M = M - 45
     print(H, M)
  