# SWEA 1859. 백만장자 프로젝트
# 유형: 그리디, 배열
# 기초 문제 적응
"""
input tc/N/가격
3
3
10 7 6
3
3 5 9
5
1 1 3 1 2
"""

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    prices = list(map(int, input().split()))

    max_price = 0
    money = 0

    for i in range(N-1, -1, -1):
        # N-1: 마지막 인덱스부터, -1: 0번 인덱스까지 포함, -1: 거꾸로
        # 현재 가격이 최대가격보다 크면, 최대가격 갱신
        if prices[i] > max_price:
            max_price = prices[i]
        # 현재 가격이 최대가격보다 작으면, 이익 누적
        else:
            money -= prices[i]
            money += max_price

    print(f'#{tc} {money}')


# 부족했던 점
"""
1. 문제 이해가 안 됐음
2. 처음에는 전체 다 보는 것에만 집중해서 순서대로 비교했더니, 그러면 최대가격에서 판매 후 남은 것들은 그 기간 내에서 또 코드를 영원히 반복해야하는 문제
3. 거꾸로 반복문 돌리는 것이 핵심 !! 
"""