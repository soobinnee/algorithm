# 백준 2753번 윤년문제
# 윤년의 조건을 if문에 넣어 원하는 결과 출력 and와 or 이용
A = int(input())
if (A%4 == 0) and ((A%400==0) or (A%100 !=0)):
  print(1)
else:
  print(0)
