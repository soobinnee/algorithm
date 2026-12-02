# swea 1946번 간단한 압축 풀기

T = int(input())

for tc in range(1, T+1):
    n = int(input())
    s = ''
    for _ in range(n):
        char, num = input().split()
        s += char*int(num)
    print(f"#{tc}")
    for i in range(0,len(s),10):
        print(s[i:i+10])