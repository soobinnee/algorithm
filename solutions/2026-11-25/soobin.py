# 백준 2903번 중앙 이동 알고리즘
# 전체 점의 개수를 구하려 했는데 그것보다 한 변의 점의 개수를 구하는 방향이 더 빠름

n = int(input())

dot = 2

for i in range(1,n+1):
    dot = (dot*2)-1

print(dot**2)