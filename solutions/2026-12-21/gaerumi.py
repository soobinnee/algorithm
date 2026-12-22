# SWEA 1217 거듭제곱
# 날짜: 26-12-21
# 유형: 재귀호출

def power(N,M):
    # 종료조건
    if M == 0:
        return 1

    # 재귀호출
    return N*power(N,M-1)

for tc in range(1,11):
    tc = int(input())
    N,M = map(int, input().split())

    result = power(N,M)

    print(f'#{tc} {result}')