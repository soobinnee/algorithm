# 백준 1541번 잃어버린 괄호

arr = input().split('-')
new_arr = []
for i in arr:
  nums = i.split('+')
  s = sum(map(int,nums))
  new_arr.append(s)

result = new_arr[0] - sum(new_arr[1:])
print(result)