# swea 1959 두 개의 숫자열
# 유형: 배열, 구현
# 배열 처리 연습

# 마주보는 숫자끼리 곱해서 더한 총합의 최댓값을 구하기

T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    # 무조건 배열 A에 길이가 더 짧은 것 두기(코드 간편화)
    if len(A) > len(B) :
        A, B = B, A
        N, M = M, N

    # 총합이 음수일 수도 있으니까 '-무한대'로 값 설정
    max_total = float('-inf')

    for j in range(M-N+1):  # j는 숫자열을 몇 칸 이동할지
        total = 0
        for i in range(N):  # 더 짧은 배열의 길이 N. 마주보는 숫자 개수
            total += A[i] * B[i+j]

        if total > max_total:
            max_total = total

    print(f'#{tc} {max_total}')


"""
[풀이 후 느낀 점]
1. 처음에는 빈자리 0으로 채우려고 했는데, 인덱스만 변경해도 됨
2. 이중 for문 사용***
3. 최댓값을 구할 때는 모든 결과가 음수일 가능성도 고려할 것
4. for문 적을 때 이동하지 않은 처음 위치도 포함해야 하니까 M-N+1번 반복

[오늘의 패턴]
# 배열을 일정한 범위 안에서 이동시키는 문제
# 실제 배열을 변경하기보다는 인덱스(i+j)를 활용하자
"""