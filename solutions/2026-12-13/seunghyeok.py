# swea-29948
T = int(input())

for tc in range(1,T+1):
    M = int(input())
    
    N = 0
    S = 0
    result = 0
    
    while S < M:
        N = N + 1
        S = S + N
    
    print(f'#{tc} {N}')
        
        
        