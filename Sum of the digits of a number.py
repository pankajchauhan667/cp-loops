
N = int(input("Enter number: "))
sum = 0
while N > 0:
    digit = N % 10
    sum += digit
    N //= 10
print("Sum of digits =", sum)
