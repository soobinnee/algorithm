# swea 5356 의석이의 세로로 말해요
# 날짜: 2026.11.28
# 유형: 2차원 배열, 문자열 -> 문자열 및 배열 활용

# 풀이 코드 작성
T = int(input())
for tc in range(1, T+1):
    arr = [list(input()) for i in range(5)]

    result = ''                 # 배열 저장할 곳

    for col in range(15):       # 한 배열의 최대 글자수 15
        for row in range(5):    # 총 5줄
            if col < len(arr[row]):
                result += arr[row][col]

    print(f'#{tc} {result}')



# 느낀 점
"""
- 문자와 숫자가 섞이 문자열은 map(int) 말고 그냥 list(input())으로 입력 받기
- 세로 탐색은 열(col)을 바깥쪽으로 행(row)를 안쪽 반복문에 배치하기
- 반복문 순서와 상관 없이 배열 접근은 항상 arr[row][col]
- 해당 행이 비어있는지 확인하는 조건 if arr[row]
- 문자열마다 길이가 다르니까 col < len(arr[row])로 인덱스 범위 확인하기
"""