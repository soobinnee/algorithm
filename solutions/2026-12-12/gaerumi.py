# SWEA 6190 정곤이의 단조 증가하는 수
# # 날짜: 26-12-12
# 유형: 완전탐색, 숫자 처리(난이도:D3)
# 경우의 수 탐색 및 조건 확인 연습

T = int(input())
for tc in range(1,T+1):
    N = int(input())
    arr = list(map(int, input().split()))

    nums = [] # 곱한 값들을 받아놓을 빈 리스트

    for i in range(N):
        for j in range(i+1, N):
            nums.append( arr[i] * arr[j] )
 
    max_cnt = -1

    for num in nums:
        num = str(num)

        for i in range(len(num)-1):
            if num[i] > num[i+1]:
                break
        else:
            cnt = int(num)

            if cnt > max_cnt:
                max_cnt = cnt

    print(f'#{tc} {max_cnt}')

"""
[풀이 후 느낀 점]
1. 이중 for문 안쪽에서 범위만 range(i+1,N)로 설정하면, 
    2차원 표에서 대각선 기준 오른쪽 위만 탐색 가능
2. 정수의 자릿수를 하나씩 비교하려면 str 문자열로 변환해야함
    - 한 자리 숫자 문자는 문자열이어도 비교 가능 ex '3' < '4'
    - 단 최댓값 비교하려면 다시 정수로 바꿔야하마
3. num[i] num[i+1] 비교하려면 i 범위 주의하기 range(len(num)-1)
    헷갈리면 직접 써보기
4. for-else 문법 기억하기
    if-else, for-else는 다름
    for-else는 break없이 반복문이 끝났을 때 실해오딤
    모든 조건을 만족하는 경우에만 쓸 수 잇음
5. break와 들여쓰기 주의
    - 어떤 조건에서 실행되어야하는지를 생각하면서 코드를 작성하기
    - break는 자신이 속한 가장 안쪽 반복문만 종료함
"""