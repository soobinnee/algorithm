# swea 1940번 가랏! RC카!

T = int(input())
for tc in range(1,T+1):
    n = int(input())
    speed, distance = 0, 0
    for _ in range(n):
        command = list(map(int, input().split()))
        option = command[0]

        if option == 1:
            speed += command[1]
        elif option == 2:
            speed = max(0, speed - command[1])
        distance += speed
    print(f"#{tc} {distance}")