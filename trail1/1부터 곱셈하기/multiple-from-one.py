from math import factorial

N = int(input())

for i in range(1,11):
    a = factorial(i)
    if a>=N:
        break
print(i)
