# 1230 암호문
# 날짜: 26-12-11
# 유형: 리스트, 구현(난이도: D3)
# 리스트 삽입, 삭제 및 추가 연습

for tc in range(1,11):
    N = int(input())  # 암호문의 개수
    passwords = list(map(int, input().split()))  # 원본 암호문 뭉치(실제 암호)
    M = int(input())  # 명령어의 개수
    commands = input().split() # 명령어(일단 문자열로 받기)_작업메시지

    idx = 0 # 명령어들을 처리하기 위한 인덱스 번호
    for i in range(M):

        # 삽입
        if commands[idx] == 'I':
            x = int(commands[idx+1]) # x번째
            y = int(commands[idx+2]) # 바로 다음에 y개 암호문 삽입
            s = list(map(int, commands[idx+3:idx+y+3])) # s는 덧붙일 암호문

            for j in range(y):
                passwords.insert(x+j, s[j])

            idx += y+3

        # 삭제
        elif commands[idx] == 'D':
            x = int(commands[idx+1])
            y = int(commands[idx+2])

            for j in range(y):
                passwords.pop(x) # x번째 인덱스의 숫자 삭제

            idx += 3
            

        # 추가       
        elif commands[idx] == 'A':
            y = int(commands[idx+1])
            s = list(map(int, commands[idx+2:idx+y+2]))

            passwords.extend(s)

            idx += y+2

    print(f'#{tc}', *passwords[:10])

"""
[풀이 후 느낀 점]
0. 와 개어려움.. input 받는 것부터 대박 어려웠다
1. 문자 숫자 섞여있는 건 일단 문자열로 받고, 숫자파트는 잊지말고 int()로 변환하기
2. 명령어마다 길이가 다르기 때문에 idx 직접 관리해야함
    - i: 명령어 처리한 반복 횟수
    - idx: 현재 읽고 있는 명령어 인덱스
3. 슬라이싱 범위 설정에 주의   
    - [시작 idx : 시작 idx+가져올개수]
    - 끝 인덱스가 포함되지 않는다고 무작정 1을 더하는 게 아님
4. 내장함수 특징
    - insert(인덱스, 넣을 것)
    - pop(x): x번째 인덱스 삭제
    - extends(s): 리스트 내부의 원소들을 한꺼번에 추가
    - appends(s): 리스트 자체를 하나의 원소로 추가
5. 리스트 앞에 * 붙이면 대괄호나 쉼표 없이 출력 가능
    - print(f'#{tc}', *passwords[:10])
"""