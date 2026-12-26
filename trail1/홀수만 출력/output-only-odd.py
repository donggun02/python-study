A,B = input().split()
A,B = int(A),int(B)

if A%2==1:
    if B%2==1:
        for i in range(A,B+1,2):
            print(i,end=" ")