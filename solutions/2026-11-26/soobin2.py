# 9506번 약수들의 합

while True:
    n = int(input())

    if n == -1:
        break

    arr = []

    for i in range(1,n):
        if n % i == 0:
            arr.append(i)
    
    if sum(arr) == n:
        print(f"{n} = {' + '.join(map(str, arr))}")
    else:
        print(f"{n} is NOT perfect.")