#swea-1859
T = int(input())

for tc in range(1, T+1):

    N = int(input())
    arr = list(map(int, input().split()))

    max_price = 0
    answer = 0

    for i in range(N-1, -1, -1):

        if arr[i] > max_price:
            max_price = arr[i]

        else:
            answer += max_price - arr[i]

    print(f'#{tc} {answer}')