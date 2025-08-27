
N = int(input("Enter number: "))
original = N
rev = 0
while N > 0:
    digit = N % 10
    rev = rev * 10 + digit
    N //= 10

if original == rev:
    print("Palindrome")
else:
    print("Not a palindrome")
