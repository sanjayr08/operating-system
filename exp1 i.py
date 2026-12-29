import os

a, b, c = 25, 47, 12
print("Numbers :", a, b, c)
if a > b and a > c:
    print("Largest :", a)
elif b > c:
    print("Largest :", b)
else:
    print("Largest :", c)

n = 7
if n % 2 == 0:
    print(n, "is EVEN")
else:
    print(n, "is ODD")

for path in ["/etc/passwd", "/tmp", "/no/such/file"]:
    if os.path.isfile(path):
        print(path, "-> regular file, readable =", os.access(path, os.R_OK))
    elif os.path.isdir(path):
        print(path, "-> directory")
    else:
        print(path, "-> does not exist")

for choice in [1, 2, 3, 9]:
    x, y = 20, 5
    if choice == 1:
        print("Choice 1: Addition      =", x + y)
    elif choice == 2:
        print("Choice 2: Subtraction   =", x - y)
    elif choice == 3:
        print("Choice 3: Multiplication =", x * y)
    else:
        print("Choice", choice, ": Invalid choice")

num = 5
print("Multiplication table of", num, "(for loop):")
for i in range(1, 6):
    print(" ", num, "x", i, "=", num * i)

fact, i = 1, 1
while i <= num:
    fact = fact * i
    i = i + 1
print("Factorial of", num, "(while loop) =", fact)

value, total = 12345, 0
while value > 0:
    total += value % 10
    value //= 10
print("Sum of digits of 12345 =", total)
