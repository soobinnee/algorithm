#swea-1206
for tc in range(1, 11):

    N = int(input())
    arr = list(map(int, input().split()))

    answer = 0

    for i in range(2, N-2):

        left = max(arr[i-2], arr[i-1])
        right = max(arr[i+1], arr[i+2])

        max_height = max(left, right)

        if arr[i] > max_height:
            answer += arr[i] - max_height

    print(f"#{tc} {answer}")