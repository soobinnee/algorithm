# swea 1961번 숫자 배열 회전

T = int(input())
for tc in range(1,T+1):
    n = int(input())
    arr = []
    for _ in range(n):
        row = list(map(int,input().split()))
        arr.append(row)

    rotations = []
    current = arr
    for _ in range(3):
        result = []
        for j in range(n):
            col = []
            for i in range(n-1,-1,-1):
                col.append(current[i][j])
            result.append(col)
        rotations.append(result)
        current = result
    print(f"#{tc}")

    for i in range(n):
        row90 = ''.join(map(str,rotations[0][i]))
        row180 = ''.join(map(str,rotations[1][i]))
        row270 = ''.join(map(str,rotations[2][i]))
    
        print(row90,row180,row270)