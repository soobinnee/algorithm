# 1979 어디에 단어가 들어갈 수 있을까
# 날짜: 26-12-09
# 유형: 배열, 구현
# 연속 구간 탐색 및 조건 처리 연습

T = int(input())
for tc in range(1,T+1):
    N, K = map(int, input().split())
    arr = [list(map(int, input().split())) for i in range(N)]

    # 단어가 들어갈 수 있는 자리의 개수
    cnt = 0
    # 가로 탐색
    for r in range(N):
        length = 0 # K 길이 판단하기
        for c in range(N):
            if arr[r][c] == 1:
                length += 1
            else: 
                if length == K:
                    cnt += 1
                length = 0
        # 한 행의 탐색이 끝났을 때 확인
        if length == K:
            cnt += 1
    for c in range(N):
        length = 0
        for r in range(N):
            if arr[r][c] == 1:
                length += 1
            else:
                if length == K:
                    cnt += 1
                length=0
        if length == K:
            cnt += 1

    print(f'#{tc} {cnt}')

"""
[풀이 후 느낀 점]
1. 연속된 숫자의 개수를 구할 땐 리스트에 담지 말고 그냥 개수 누적하기
2. 반복문 끝나는 경계 조건도 고려하기
    마지막 칸이 1이면 0을 만나지 않아도 반복문이 끝나니까
    안쪽 반복문 끝난 후에도 확인 한 번 더 해줘야함 length==K
3. map에서 int로 받았으니까 '1' 아니고 그냥 정수 1
4. 풀이 방향 생각은 잘 하는데 이를 코드로 옮기는 게 자꾸 어려움
    좀 구체적으로 짜자
"""