#  1961 숫자 배열 회전
# 날짜: 26-12-15
# 유형: 2차원 배열, 인덱스 처리 (난이도: D2)

T = int(input())
for tc in range(1,T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for i in range(N)]

    # 90도 회전 탐색
    rotate90 = []
    for c in range(N):
        result1 = ''
        for r in range(N-1,-1,-1):
            result1 += str(arr[r][c])
        rotate90.append(result1)

    # 180도 회전 탐색
    rotate180 = []
    for r in range(N):
        result2 = ''
        for c in range(N-1,-1,-1):
            result2 += str(arr[r][c])
        rotate180.append(result2)

    # 270도 회전 탐색
    rotate270 = []
    for c in range(N-1,-1,-1):
        result3 = ''
        for r in range(N):
            result3 += str(arr[r][c])
        rotate270.append(result3)

    # 출력
    print(f'#{tc}')
    for i in range(N):
        print(rotate90[i], rotate180[i], rotate270[i])

"""
[풀이 후 느낀 점]
일단 대박 어렵다...
1. 배열 회전한다고 해서 실제 원소의 위치를 옮길 필요가 없음
2. 이중for문 순서 주의하기
    - 바깥 for문: 기준이 되는 행 또는 열
    - 안쪽 for문: 실제로 숫자를 가지고 오는 '방향'
    - 즉, 더 자주 변하는 인덱스가 안쪽 반복문
3. 회전 각도에 따른 탐색방향 구분하기
    - 90도: 열은 정방향, 행은 역방향
    - 180도: 행과 열 모두 역방향
    - 270도: 열은 역방향, 행은 정방향
4. 변수 초기화 위치 항상 조심할 것
5. 인덱스 처리가 막막할 때는 직접 쓰면서 하기
    원하는 숫자를 어떤 순서로 가지고 와야하는지 눈으로 보며 먼저 확인하기
"""