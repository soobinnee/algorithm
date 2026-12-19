# 백준 1181번 단어 정렬
# lambda로 조건 세우기

n = int(input())
arr = []
for _ in range(n):
    arr.append(input())

arr = list(set(arr))
arr.sort(key =lambda word: (len(word), word))

for word in arr:
    print(word)