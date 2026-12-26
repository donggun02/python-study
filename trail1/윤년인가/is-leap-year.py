# Y%4==0 -> 윤년 예외적으로 100으로 나누어 떨어지면 평년 400으로 나누어 떨어지면 윤년

Y = int(input())

# if Y%4==0:
#     if Y%400==0:
#         print("true")
#     elif Y%100==0:
#         print("false")
#     else:
#         print("true")
# else:
#     print("false")

if Y%4==0:
    if Y%100==0:
        if Y%400==0:
            print("true")
        else:
            print("false")
    else:
        print("true")
else:
    print("false")