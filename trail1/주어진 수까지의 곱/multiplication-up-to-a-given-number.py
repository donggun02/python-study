A,B = map(int,input().split())
mult = 1
for i in range(A,B+1):
    mult*=i

print(mult)