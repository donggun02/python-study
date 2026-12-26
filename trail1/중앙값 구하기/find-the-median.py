A,B,C = input().split()
A,B,C=int(A),int(B),int(C)

if A<B:
    if B<C:
        print(B)
    else:
        if A<C:
            print(C)
        else:
            print(A)
else: #A>B
    if A<C: # B<A<C
        print(A)
    else: #A>C 
        if B<C: #B<C<A 
            print(C)
        else: #B>C ,A>B -> A>B>C
            print(B)

