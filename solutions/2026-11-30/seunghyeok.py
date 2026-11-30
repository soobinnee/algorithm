#백준 2525번

A, B = map(int, input().split())
C = int(input())

if A==23:
  if B+C < 60:
    print(A, B+C)
  else:
    print(A+((B+C)//60)-24, ((B+C)%60))
    
else:
  if B+C < 60:
    print(A, B+C)
  else:
    if A+((B+C)//60) >= 24:
      print(A+((B+C)//60)-24, ((B+C)%60))
    else:
      print(A+((B+C)//60), ((B+C)%60))