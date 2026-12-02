T = int(input())
for tc in range(1, T + 1):
    N, M = map(int, input().split())

    board = []
    for i in range(N):
        board.append([0] * N)    # N*N 배열 만들기

    mid = N // 2
    board[mid - 1][mid - 1] = 2
    board[mid][mid] = 2
    board[mid - 1][mid] = 1
    board[mid][mid - 1] = 1 # 가운데 디폴트값

    #8방향
    di = [-1, 1, 0, 0, -1, -1, 1, 1]
    dj = [0, 0, -1, 1, -1, 1, -1, 1]

    #M번 돌 놓기
    for _ in range(M):
        x, y, c = map(int, input().split())
        i, j = x - 1, y - 1       # 문제 좌표는 1부터 시작하니까 -1
        board[i][j] = c           # 돌 놓기
        stone = 3 - c             # 순서에 따라 돌 변경

        # 8방향 각각 확인
        for k in range(8):
            ni, nj = i + di[k], j + dj[k] # 상대의 돌이면 전진
            while 0 <= ni < N and 0 <= nj < N and board[ni][nj] == stone:
                ni += di[k]
                nj += dj[k]

            if 0 <= ni < N and 0 <= nj < N and board[ni][nj] == c:
                ni -= di[k]
                nj -= dj[k] #처음 놓은 돌을 제외하고 지나온 돌 뒤집기
                while (ni, nj) != (i, j):
                    board[ni][nj] = c
                    ni -= di[k]
                    nj -= dj[k]

    # 흑, 백 개수 세기
    black = 0
    white = 0
    for row in board:
        black += row.count(1)
        white += row.count(2)

    print(f'#{tc} {black} {white}')