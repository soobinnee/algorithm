# swea 4615번 재미있는 오셀로 게임
# 0: 빈칸, 1: 검은돌, 2: 흰돌
T = int(input())

dr = [-1,-1,-1,0,0,1,1,1]
dc = [-1,0,1,-1,1,-1,0,1]

for tc in range(1,T+1):
    black, white = 0, 0
    n, m = map(int,input().split())
    arr = [[0] *n for _ in range(n)]
    mid = n//2
    arr[mid-1][mid-1] = 2
    arr[mid-1][mid] = 1
    arr[mid][mid-1] = 1
    arr[mid][mid] = 2
    for _ in range(m):
        x, y, color = map(int,input().split())
        r,c = y-1, x-1
        arr[r][c] = color

        for d in range(8):
            temp = []
            nr = r+dr[d]
            nc = c+dc[d]

            while 0 <= nr < n and 0 <= nc < n:
                if arr[nr][nc] == 0:
                    break
                elif arr[nr][nc] == color:
                    for a, b in temp:
                        arr[a][b] = color
                    break
                else:
                    temp.append((nr,nc))
                nr += dr[d]
                nc += dc[d]

    for i in range(n):
        for j in range(n):
            if arr[i][j] == 1:
                black += 1
            elif arr[i][j] == 2:
                white += 1

    print(f"#{tc} {black} {white}")