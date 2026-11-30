# swea 1946 간단한 압축 풀기
# 유형: 문자열, 구현, 반복문
# 문자열 처리 및 반복문 연습

T = int(input())
for tc in range(1, T+1):
    N = int(input())

    result = ''

    for i in range(N):
        C, K = input().split()
        K = int(K)

        result += C*K

    print(f'#{tc}')

    #10글자씩 나누기
    for i in range(0, len(result), 10):
        print(result[i:i+10])

        
"""
[풀이 후 느낀 점]
1.문자열과 정수가 섞여있을 땐 각각 자료형 처리해야함
    일단 문자열로 받고, input.split(), 그다음 정수 int(K)
2. 문자열 이어붙이는 건 +=, 곱셈으로 반복 가능
3. 슬라이싱의 끝값은 글자수가 아니라 끝 인덱스
4. 슬라이싱으로 해서 10글자씩 가져오려면 [i:i+10]
    마지막에 남은 글자가 10개 미만이어도 슬라이싱은 오류가 발생하지 않는다. 
    
[오늘의 패턴]
# 일정한 길이로 문자열을 나누어야한다면,
# range의 증가폭과 슬라이싱을 함께 활용하자
"""