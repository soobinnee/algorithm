# swea 1206 View
# 유형: 배열, 구현
# 주변 값 비교 및 조건 처리 연습

T = 10
for tc in range(1, 11):
    N = int(input())
    height = list(map(int, input().split()))

    view = 0

    for i in range(2,N-2):
        max_height = max(height[i-2],height[i-1],height[i+1],height[i+2])

        if height[i] <= max_height:
            continue
        else:
            view += height[i] - max_height

    print(f'#{tc} {view}')

"""
[풀이 후 느낀 점]
1. 인덱스i와 실제값height[i]를 구분해야 함
2. max()는 여러 값을 직접 넣어서 비교 가능!!!!!

- 로직은 다 이해했는데, 이걸 코드로 구현하는 게 약간 헷갈렸음
- 예전에 풀었던 거긴 했지만 그래도 스스로 로직 다 짠 게 뿌듯 !!
"""