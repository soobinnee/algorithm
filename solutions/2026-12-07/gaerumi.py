# 2001 파리퇴치
# 날짜: 26-12-07
# 유형: 2차원 배열, 완전탐색
# 배열 인덱스 및 구간 합 계산 연습

T = int(input())
for tc in range(1,T+1):
    N,M = map(int, input().split())
    arr = [list(map(int, input().split())) for i in range(N)]

    max_total = 0

    # 파리채의 시작 위치
    for r in range(N-M+1):
        for c in range(N-M+1):

            # 죽는 파리의 개수
            total = 0

            for i in range(M):
                for j in range(M):
                    total += arr[r+i][c+j]

            if total >= max_total:
                max_total = total
                

    print(f'#{tc} {max_total}')

'''
[풀이 후 느낀 점]

1. 처음에는 파리채 내부 탐색해서 더하는 이중 for문만 생각했었는데
    파리채 자체의 시작위치를 이동시키는 이중 for문도 필요했음
2. 4중 for문의 역할을 구분해서 생각하기
    - r,c: 파리채의 시작 위치
    - i,j: 파리채 내부의 탐색 위치
    - arr[r+i][c+j]로 실제 배열의 위치에 접근
3. 배열 밖으로 벗어나지 않게 범위 주의하기 (N-M+1)
4. 변수 초기화 위치 주의하기
    - total은 파리채 시작 위치가 바뀔 때마다 초기화
    - max_total은 테스트 케이스마다 초기화
'''