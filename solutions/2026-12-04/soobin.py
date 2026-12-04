# swea 1206번 1일차 - View

for tc in range(1,11):
    n = int(input())
    arr = list(map(int,input().split()))
    answer = 0

    for i in range(2,n-2):
        max_height = max(arr[i-2],arr[i-1],arr[i+1],arr[i+2])

        if arr[i] > max_height:
            answer += (arr[i]-max_height)
    
    print(f"#{tc} {answer}")