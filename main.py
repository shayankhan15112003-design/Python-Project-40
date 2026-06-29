a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

temp = a

a = c
c = b
b = temp

print("After swapping:")
print("A =", a)
print("B =", b)
print("C =", c)