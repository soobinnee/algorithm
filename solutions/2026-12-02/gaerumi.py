# 4615 재미있는 오셀로 게임
# 날짜: 26-12-02
# 유형: 2차원 배열, 시뮬레이션
# 방향 탐색 및 배열 상태 변경 연습

T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    moves = [list(map(int, input().split())) for i in range(M)]
    
    # 빈 보드 만들기
    board = [[0]*N for i in range(N)]

    # 가운데 돌 놓인 곳의 인덱스 구하기
    a = N//2 - 1
    b = N//2

    # 가운데 돌 4개 배치
    board[a][a] = 2
    board[b][b] = 2
    board[b][a] = 1
    board[a][b] = 1

    # 8방향 설정(상하좌우, 대각선)
    dr = [-1,1,0,0,-1,-1,1,1]
    dc = [0,0,-1,1,-1,1,-1,1]

    # 입력받은 위치에 돌 놓기
    for x,y,ball in moves:
        r = y-1
        c = x-1
        board[r][c] = ball

        # 8방향 탐색
        for d in range(8):
            nr = r+dr[d]
            nc = c+dc[d]
            temp = [] # 나중에 뒤집을 수도 있는 상대방 돌 좌표 저장만 하자

            # 상대방 돌의 위치 저장
            enemy = 3 - ball
            while 0 <= nr < N and 0 <= nc < N:
                # 현재 확인 중인 돌이 상대방 돌이 아니라면 반복문을 멈춰라
                # 내 돌이나 빈칸이라면 break, 상대 돌일 때만 계속 진행
                if board[nr][nc] != enemy:
                    break

                # 상대방 돌의 위치 정하기
                # break가 실행되지 않았다면 현재 위치는 상대방 돌
                temp.append([nr,nc])
                # 원래위치r,c가 아니라 현재 탐색위치 nr,nc를 기준으로 한 칸 더 이동
                nr += dr[d]
                nc += dc[d]

            # 끝에 내 돌이 있다면 뒤집기
            if 0 <= nr < N and 0 <= nc < N:
                # 마지막 돌이 내 돌인지 확인
                if board[nr][nc] == ball:
                    # temp에 저장했던 돌을 하나씩 뒤집기
                    for i, j in temp:
                        board[i][j] = ball

        # 흑돌, 백돌 개수 새기
    black = 0
    white = 0

    # count()는 리스트에 특정 값이 몇 개 들어있는지 세어주는 파이썬 함수
    for row in board:
        black += row.count(1)
        white += row.count(2)

    print(f'#{tc} {black} {white}')

"""
[풀이 후 느낀 점]
1. 입력 및 2차원 배열
    - 빈 2차원 배열 생성: [[0]*N for i in range(N)]
    - 문제의 좌표는 1부터, 리스트의 인덱스는 0부터 시작함. 맞춰주기
    - board[행][열]임 (x,y)와 순서 반대
2. 8방향 델타 탐색
    - 상하좌우 + 대각선 하려면 총 8방향
3. 한 방향으로 여러 칸 탐색하기
    - 몇 칸을 이동해야할지 모를 때는 while문 사용하기
4. 임시로 담아두기 위한 리스트 쓰기
    - 상대방 돌 발견하자마자 바로 뒤집으면 안 되고, append((nr,nc))로 임시 저장후, 끝에 돌이 있을 때 한꺼번에 변경
    - 방향마다 temp 초기화하기
5. 새롭게 배운 표현
    - 적 색깔은 3 - ball
    - 리스트 값 개수 세는 건 .count()
6. 부족했던 점
    - 규칙은 이해했지만 코드로 구현하는 게 너무 어려웠음
    - 반복문이 중첩되니까 구분이 헷갈림
"""
# [오늘의 패턴]
# 여러 방향으로 일정하지 않은 거리만큼 탐색해야 한다
# → for문으로 방향을 선택하고 while문으로 이동한다.

# 특정 조건을 만족해야 값을 변경할 수 있다
# → 임시 리스트에 저장한 후 조건이 충족되면 변경한다.