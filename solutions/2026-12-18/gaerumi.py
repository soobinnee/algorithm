# 1220 Magnetic
# 날짜: 26-12-17
# 유형: 배열 탐색, 상태 관리(난이도: D3)

T = 10
for tc in range(1,T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for i in range(N)]

    cnt = 0

    # 한 열씩 위에서 아래로 탐색해야하는 거니까 바깥 반복문에 c
    for c in range(N):
        found = False
        for r in range(N):
            if arr[r][c] == 1:
                found = True
            elif arr[r][c] == 2 and found == True:
                cnt += 1
                found = False

    print(f'#{tc} {cnt}')

"""
[풀이 후 느낀 점]
1. 처음에는 자성체를 직접 이동시켜야하나? 했었는데
    그냥 1에서 2로 바뀌는 경우만 세면 되는 비교적 간단한 문제였음
    복잡해보인다고 지레 겁먹지 말기
2. 이중 for문 순서 결정하기
    - 행 우선 탐색: r -> c
    - 열 우선 탐색: c -> r
3. 조건 잘 쓰기
"""