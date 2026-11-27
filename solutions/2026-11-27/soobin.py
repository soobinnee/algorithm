# 2798번 블랙잭

n, m = map(int,input().split())
arr = list(map(int,input().split()))

max_sum = 0 
for i in range(n):
    for j in range(i+1,n):
        for k in range(j+1,n):
            arr_sum = arr[i]+arr[j]+arr[k]
            if arr_sum <= m:
                if max_sum < arr_sum:
                    max_sum = arr_sum
print(max_sum)