#swea 1217 거듭제곱 문제
for i in range(10):
    Num = int(input())
    A, B = map(int, input().split())
    
    result = 1
    
    for i in range(B):
        result = result * A
    print(f'#{Num} {result}') 
     