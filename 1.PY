a = 20
b = 5
print("Addition:",a+b)
print("subtraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("Floor Division:",a//b)
print("Exponent:",a**b)

a = int(input("Enter a number:"))
b = int(input("Enter a number:"))
c = int(input("Enter a number:"))

if (a>b and a>c):
    print("Largest number is",a)
elif (b > a and b > c):
    print("Largest number is",b)
else:
    print("Largest number is",c)

a = 70
b = 6
print("with decimal:",a/b)
print("without decimal:",a//b)
print("Remainter:",a%b)

n = 12345
print(int(str(n)[::-1]))





      