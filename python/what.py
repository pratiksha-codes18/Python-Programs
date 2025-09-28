"""n=(int)(input("Enter the number:"))
a,b=0,1
for _ in range(n):
    print(a,end=" ")
    a,b=b,a+b
      
    
        
n=(int)(input("Enter the  of number:"))
a,b=0,1

for _ in range(n):
    print(a,end=" ")
    a,b=b,a+b"""
number=(int)(input("Enter the number:"))
rev=0
while number>0:
    rem=number%10
    rev=rev*10+rem
    number//= 10
print("the reverse of number is:",rev)
