# 1974 스토쿠 검증
# 날짜: 26-12-08
# 유형: 2차원 배열, 구현 (난이도: D2)
# 행, 열, 구역별 탐색 연습

T = int(input())
for tc in range(1,T+1):
    arr = [list(map(int, input().split())) for i in range(9)]

    # 일단 기본 전제를 1이라고 해놓고
    ans = 1
    # 스토쿠 검증 시작
    # 가로줄
    for r in range(9):
        check = []
        for c in range(9):
            num = arr[r][c]
            if num in check:
                ans=0
                break
            else:
                check.append(num)

    # 세로줄
    for c in range(9):
        check = []
        for r in range(9):
            num = arr[r][c]
            if num in check:
                ans=0
                break
            else:
                check.append(num)

    # 3*3 격자
    for r in range(0,9,3):
        for c in range(0,9,3):
            check = []
            for i in range(3):
                for j in range(3):
                    num = arr[r+i][c+j]
                    if num in check:
                        ans=0
                        break
                    else:
                        check.append(num)

    print(f'#{tc} {ans}')

"""
[풀이 후 느낀 점]
1. 모든 조건을 만족해야하는 문제에서는 일단 시작을 ans=1
    그 후 하나라도 위반하면 0으로 변경하기
2. 빈리스트 초기화 위치 신경쓰기
3. 가로/세로 탐색은 반복문 순서 바꾸면 끝
4. 3*3 격자 탐색
    range(0,9,3) << 다 보는 게 아님
    arr[r+i][c+j]
"""
