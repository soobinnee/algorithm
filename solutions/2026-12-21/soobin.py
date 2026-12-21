# swea 1984번 중간 평균값 구하기

T = int(input())
for tc in range(1,T+1):
    arr = list(map(int,input().split()))
    arr.sort()
    arr_mean = arr[1:-1]
    result = round(sum(arr_mean)/len(arr_mean))

    print(f"#{tc} {result}")