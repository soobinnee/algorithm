# swea 3282번 0/1 Knapsack

T = int(input())

for tc in range(1,T+1):
    n,k = map(int,input().split())
    arr = []
    for i in range(n):
        v, c = map(int,input().split())
        arr.append((v,c))
    
    dp = [0] * (k+1)

    for v, c in arr:
        for w in range(k,v-1,-1):
            dp[w] = max(dp[w], dp[w-v]+c)
            
    print(f"#{tc} {dp[k]}")