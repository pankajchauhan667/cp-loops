
N = int(input("Enter number: "))
rev = 0
while N > 0:
    digit = N % 10
    rev = rev * 10 + digit
    N //= 10
print("Reversed number =", rev)
