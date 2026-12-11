# SEWA 18075
T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = list(map(int, input().split()))
 
    answer = 0
 
    for i in range(N):
        block = 0
 
        for j in range(i + 1, N):
 
            if arr[i] <= arr[j]:
                block += 1
 
        drop = (N - i - 1) - block
 
        if answer < drop:
            answer = drop
             
    print(f'#{tc} {answer}')
