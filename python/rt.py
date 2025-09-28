"""number=(int)(input("Enter the number:"))
sum1=0
while number>0:
    rem=number%10
    sum1+=rem;
    number//=10
print("the sum of number is:",sum1 ) """
n=(int)(input("Enter the  of number:"))
a,b=0,1

for _ in range(n):
    print(a,end=" ")
    a,b=b,a+b
