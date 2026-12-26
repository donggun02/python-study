a_math, a_english = input().split()
b_math, b_english = input().split()
a_math, a_english, b_math, b_english = int(a_math), int(a_english), int(b_math), int(b_english)

if a_math > b_math:
    print("A")
elif a_math == b_math:
    if a_english > b_english:
        print("A")
    elif a_english < b_english:
        print("B")
else:
    print("B")
