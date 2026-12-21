# swea 1984번
T = int(input())

for tc in range(1, T+1):

    arr = list(map(int, input().split()))
    arr.sort()

    total = 0

    for i in range(1, 9):
        total += arr[i]

    answer = round(total / 8)

    print(f"#{tc} {answer}")