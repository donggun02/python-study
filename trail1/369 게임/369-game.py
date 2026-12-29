N = int(input())

arr= [3,6,9]

for i in range(1,N+1):
    a=i%10
    b=i//10%10
    c=i//100

    if i%3==0:
        print(0,end=" ")
    elif a in arr or b in arr or c in arr:
        print(0,end=" ")
    else:
        print(i,end=" ") 