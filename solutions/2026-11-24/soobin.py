# 백준 2720번 세탁소 사장 동혁

T = int(input())
for tc in range(1,T+1):
    c = int(input())
    arr = []
    for coin in (25,10,5,1): # 튜플의 원소를 순서대로 순회
        arr.append(c//coin)
        c %= coin
    print(*arr)