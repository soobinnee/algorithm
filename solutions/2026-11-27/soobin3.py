# 백준 19532 수학은 비대면강의입니다

a,b,c,d,e,f = map(int,input().split())

for x in range(-999,1000):
    for y in range(-999,1000):
        if x*a + b*y == c:
            if x*d + y*e == f:
                print(f"{x} {y}")
                break