A, B = map(int, input().split())

print(A // B, end=".")
A %= B

for i in range(20):
    A *= 10
    print(A // B, end="")
    A %= B
    