# 1961 숫자 배열 회전

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    r90 = []
    r180 = []
    r270 = []

    for i in range(N):
        a = ''
        b = ''
        c = ''
        for j in range(N):
            # 90도: i번째 열을 아래에서 위로
            a += str(arr[N-1-j][i])
            # 180도: 아래 행부터, 오른쪽에서 왼쪽으로
            b += str(arr[N-1-i][N-1-j])
            # 270도: 오른쪽 열부터, 위에서 아래로
            c += str(arr[j][N-1-i])
        r90.append(a)
        r180.append(b)
        r270.append(c)

    print(f'#{tc}')
    for i in range(N):
        print(r90[i], r180[i], r270[i])