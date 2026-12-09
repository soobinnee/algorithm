T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))

    max_v = 0
    min_v = 1000000

    for i in range(len(arr)):
        if arr[i] > max_v:
            max_v = arr[i]
        if arr[i] < min_v:
            min_v = arr[i]

    answer = max_v - min_v
    print(f'#{tc} {answer}')