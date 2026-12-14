# 1940 가랏! RC카
# 날짜: 26-12-14
# 유형: 기본 구현, 시뮬레이션 (난이도: D2)

T = int(input())
for tc in range(1,T+1):
    N = int(input())

    speed = 0       # 현재 속도
    distance = 0    # 누적 이동 거리

    for i in range(N):
        # 입력값의 개수가 일정하지 않으므로 리스트로 받기
        arr = list(map(int, input().split()))
        command = arr[0]

        if command == 1:
            speed += arr[1]
        elif command == 0:
            pass
        else:
            speed -= arr[1]

        if speed <0:
            speed = 0

        distance += speed

    print(f'#{tc} {distance}')

"""
[풀이 후 느낀 점]
1. 입력값 개수가 다르면 일단 list로 입력받기 
    - 그 다음 인덱스로 접근 !!!!
2. map(int, input().split()) 문법 정확히 기억하기
3. 항상 틀리는데, 변수 초기화 위치 주의하기
    - 명령어 반복문 내에 위치하면 이전값 다 사라진다
4. 조건문에서 아무 동작도 안 하면 pass임
5. 문제 제약사항 빠뜨리지 않기(문제 꼼꼼히 읽기)
    - 감속으로 인해 속도 음수가 되면 0으로 처리
"""