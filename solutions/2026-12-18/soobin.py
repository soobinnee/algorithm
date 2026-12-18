# SWEA 1860번 진기의 최고급 붕어빵

T = int(input())

for tc in range(1, T + 1):
    n, m, k = map(int, input().split())
    customers = sorted(map(int, input().split()))

    result = "Possible"

    for i in range(n):
        required_time = (i // k + 1) * m

        if customers[i] < required_time:
            result = "Impossible"
            break

    print(f"#{tc} {result}")