# swea 1217번 [S/W 문제해결 기본] 4일차 - 거듭 제곱

for _ in range(10):
    tc = int(input())
    n, m = map(int,input().split())
    result = 1
    for _ in range(m):
        result *= n
    
    print(f"#{tc} {result}")