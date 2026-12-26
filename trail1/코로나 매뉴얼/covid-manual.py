a_or,a_temp = input().split()
b_or,b_temp = input().split()
c_or,c_temp = input().split()

a_temp,b_temp,c_temp=int(a_temp),int(b_temp),int(c_temp)

count = 0

if a_or=="Y" and a_temp>=37:
    count = count + 1

if b_or=="Y" and b_temp>=37:
    count = count + 1

if c_or=="Y" and c_temp>=37:
    count = count + 1

if count>=2:
    print("E")
else:
    print("N")