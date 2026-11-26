# SWEA 1859. 백만장자 프로젝트
"""
유형: 그리디, 배열
기초 문제 적응
"""

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    prices = list(map(int, input().split()))

    max_price = 0
    money = 0

    for i in range(N-1, -1, -1):
        # N-1: 마지막 인덱스부터, -1: 0번 인덱스까지 포함, -1: 거꾸로
        if prices[i] > max_price:
            max_price = prices[i]
        else:
            money -= prices[i]
            money += max_price

    print(f'#{tc} {money}')