"""num=int(input("Enter the number:"))
if num%2==0:
    print(num,"is even number")
else:
    print(num,"is odd number")
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
print("Numbers before the swapping:",num1,num2)
num1=num1+num2
num2=num1-num2
num1=num1-num2
print("Numbers after the swap",num1,num2)
"""
num=int(input("Enter the number:"))
rev=0

while num>0:
    rem=num%10
    rev=rev*10+rem
    num//=10
print("The reverse of the number is:",rev)
"""

num = int(input("Enter the number: "))
rev = 0
while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10  # Update num with the result of integer division
print("The reverse of the number is:", rev)"""