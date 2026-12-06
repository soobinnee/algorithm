# swea 1953 탈주범 검거
# 유형: BFS, 그래프 탐색
# 이동 조건을 고려한 탐색 연습

# 큐를 사용하기 위해서 import하기
from collections import deque

T = int(input())
for tc in range(1,T+1):
    N, M, R, C, L = map(int, input().split())
    arr = [list(map(int, input().split())) for i in range(N)]

    # 큐 생성, 시작위치 저장
    queue = deque() 
    queue.append((R, C, 1)) # 처음 시작점(세로, 가로, 걸린 시간)

    # 방문기록
    visited = [[0]*M for i in range(N)] # 방문기록 적을 곳. 지도와 크기가 똑같고 모든 값이 0인 2차원 배열
    visited[R][C] = 1  # 맨홀 위치의 값을 1로

    # 갈 수 있는 방향 상하좌우[0,1,2,3번]
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]


    # 터널 종류 별로 이동 가능한 방향(딕셔너리로 저장)
    tunnel = {
        1: [0,1,2,3],
        2: [0,1],
        3: [2,3],
        4: [0,3],
        5: [1,3],
        6: [2,1],
        7: [0,2]
    }

    # 각 이동 방향의 반대 방향
    opposite = [1,0,3,2]

    # 방문한 장소의 개수 (맨홀 포함)
    cnt = 1

# ------------------------------
    # 이제 실제 탐색 시작
    # 큐에 들어있는 위치를 하나씩 꺼내면서 탐색
    while queue:
        r,c,time = queue.popleft()

        # 종료 조건(제한시간 도달하면 탐색 종료)
        if time == L:   # L은 탈출 후 경과된 시간
            break

        # 현재 위치의 터널 종류 확인
        now_tunnel = arr[r][c]

        # 현재 터널에서 이동 가능한 방향 탐색
        for d in tunnel[now_tunnel]:
            nr = r + dr[d]
            nc = c + dc[d]

            # 1. 지도 범위를 벗어나지 않는지
            if 0 <= nc < M and 0 <= nr < N:

                # 2. 방문하지 않고 터널이 존재하는지
                if visited[nr][nc] == 0 and arr[nr][nc] != 0:

                    # 다음 위치의 터널 종류
                    next_tunnel = arr[nr][nc]

                    # 3. 두 터널이 서로 연결되어 있는지
                    if opposite[d] in tunnel[next_tunnel]:
                        visited[nr][nc] = 1
                        queue.append((nr,nc,time+1))
                        cnt += 1
    print(f'#{tc} {cnt}')
