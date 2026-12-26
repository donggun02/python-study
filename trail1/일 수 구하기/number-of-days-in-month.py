n = int(input())

month_31 = [1,3,5,7,8,10,12]
month_30 = [4,6,9,11]

if n in month_31:
    print("31")

if n in month_30:
        print("30")

if n == 2:
    print("28")