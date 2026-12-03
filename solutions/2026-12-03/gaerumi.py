# 4012 요리사
# 날짜: 26-12-03
# 유형: 조합, 완전탐색
# 경우의 수 탐색 및 최솟값 계산


from itertools import combinations

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    ingredient = [list(map(int, input().split())) for i in range(N)]


    min_diff = float('inf')


    # 식재료 배분하기
    # 조합 사용하기 전체 식재료의 인덱스 중 절반을 뽑음
    for A in combinations(range(N), N//2):
        # A는 (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)

        B = []

        for i in range(N):
            if i not in A:
                B.append(i)

        A_score = 0
        B_score = 0

        for i, j in combinations(A, 2):
            A_score += ingredient[i][j] + ingredient[j][i]

        for i, j in combinations(B, 2):
            B_score += ingredient[i][j] + ingredient[j][i]

        diff = abs(A_score -  B_score)

        if diff < min_diff:
            min_diff = diff

    print(f'#{tc} {min_diff}')

'''
[풀이 후 느낀 점]

1. 조합을 구할 때 combinations import해오기
 - combinations(대상, 뽑을 개수)
2. 두 차이를 구할 때 음수가 나오지 않도록 abs() 사용
3. 변수의 초기화 위치
 - A_score, B_score: 조합이 바뀔 때마다 초기화
 - min_diff: 모든 조합을 비교해야하니까 반복문 밖에서 초기화
'''