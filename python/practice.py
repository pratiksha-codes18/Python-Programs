"""numbers=[]
for i in range(6):
    num=(int)(input("Enter the numbers:"))
    numbers.append(num)

if len(numbers)!=len(set(numbers)):
        print("Duplicate")
else:
      print("Unique")

tuple1=(1,2,3,4)
a,b,c,d=tuple1
print("a=",a)
print("b=",b)
print("c=",c)
print("d=",d)

def area_calxulate(side):
    return side*side
s=(int)(input("Enter the number:"))
result=area_calxulate(s)
print("the area of square is:",result)


s=(int)(input("Enter the number:"))
sum1=0
while  s>0:
  rem=s%10
  sum1+=rem
  s//=10
print("the sum of numbers is:",sum1)  


list1=[1,2,3,4]
average=sum(list1)/len(list1)
print("the average of list is:",average)

str1="general12"
str2="kaka"
str3="k"
print(str1[:2]+str1[-2:] if len(str1)>=2 else " ")


n=(int)(input("how many numbers"))
numbers=set()
for i in range(n):
     num=(int)(input("enter the number:"))
     numbers.add(num)
li=list(numbers)

length=0
for _ in li:
    num+=1


max_val=li[0]
min_val=li[0]
total=0
for num in li:

    if num>max_val:
        max_val=num
    if num<min_val:
        min_val=num
    total+=num
print("set:",li)
print("length:",num)
print("Maximum:",max_val)
print("Minimum:",min_val)
print("Sum:",total)


text=input("Enter the string:")

choice=input("type 'u' for uppercase and 'l' for lowercase")

if choice=='u':
           print("The text in uppercase:",text.upper())
elif choice=='l':
    print("the text in lowercase:",text.lower())

else:
    print("invalid choice")


n=(int)(input("Enter the number:"))
for n in range(2,n+1):
    is_prime=True
    for i in range(2,n):
        if(n%i==0):
            is_prime=False
            break
    if(is_prime):
        print(n)


n=(int)(input("enter the number:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b
        


n=(int)(input("how many numbers:"))

numbers=[]
for i in range(n):

    num=(int)(input("Enter the number:"))
    numbers.append(num)
tuple1=tuple(numbers)    
mid=len(numbers)//2
print("the forst half:",tuple1[:mid])
print("the second half:",tuple1[mid:])

string=input("Enter the string:")
if(string==string[::-1]):
   print(f"{string} is palindrome")
else:
    print(f"{string}  is not palindrome")
 
n=(int)(input("how many numbers:"))

numbers=[]
for i in range(n):
    num=(int)(input("Enter the number:"))
    numbers.append(num)

tuple1=tuple(numbers)
print("Tuple:",tuple1)
print("maximum:",max(tuple1))
print("Minimum:",min(tuple1))
print("Sum:",sum(tuple1))

n=(int)(input("enter the number:"))
for  n in range(2,n+1):
     is_prime=True
     for i in range(2,n):
         if(n%i==0):
             is_prime=False
             break
     if(is_prime):
         print(n)

n=(int)(input("enter the number:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b

n=5
squares={}
for i in range(1,n+1):
    squares[i]=i*i
print(squares)   


string="Pratikha"
count=0
for i in string:
    count+=1
print("the length of string is:",count)    

n=(int)(input("how many numbers:"))
numbers=[]
for i in range(n):
    num=(int)(input("Enter the number:"))
    numbers.append(num)
my_list=list(set(numbers))
print(my_list)


string=input("Enetr the string:")
string=string.lower()
vowels="aeiou"
if all(v in string for  v in vowels):
    print("accepted:")
else:
    print("Not accepted:")

n=(int)(input("Enter the number:"))
rev=0
while n>0:

    rem=n%10
    rev=rev*10+rem
    n//=10
print("the reverse of the number is:",rev)


from collections import Counter
string="Hello all"
result=Counter(string)
print(result)


tuple1=(1,2,3,4)
tuple2=(5,6,7,8)
New_tuple=tuple1+tuple2
print(New_tuple)


sentence="Pratiksha what what"
text=sentence.split()
word_count={}
for word in text:
    if word in word_count:
        word_count[word]+=1
    else:
         word_count[word]=1
print(word_count)         
 

set1={12,3,4,5,6}
average=sum(set1)/len(set1)
print("the average of numbers is:",average)

x={"key1":1,"key2":2,"key3":3}
y={"key1":1,"key2":2}
for key in x:
    if key in y and x[key]==y[key]:
        print(f"{key}:{x[key]} peresen in both x and y")
 
set1={23,43,0}
print("Maximum:",max(set1))
print("Minimum:",min(set1))

n=5
squares={}
for i in range(1,n+1):
    squares[i]=i*i
print(squares)   

import itertools
data={1:['a','b'],2:['c','d']}
values=data.values()
combinations=itertools.product(*values)
for combo in combinations:
    print(''.join(combo))


def sum_to_n(number):
    total=0
    for i in range(number+1):
        total+=i
    return total
tuple1=(1,2,3,4,3,4,6,7)
repeated=[]
for i in tuple1:
    if tuple1.count(i)>1 and i not in repeated:
        repeated.append(i)
        
print("repeated items:",repeated)
num=(int)(input("Enter the number:"))
result=sum_to_n(num)
print("the sum of numbers from 0 to",num,"is:",result)


T={4,2,6,8,1,8,10}
result=tuple(sorted(T))
print(result)

tuple1=(1,2,3,4,5,6,2,3,4)

repeated=[]
for i in tuple1:
    if tuple1.count(i)>1 and i not in repeated:
        repeated.append(i)
print(repeated)        

def check_range(num,start,end):

    if start<=num<=end:
        print("in the range:")

    else:
         print("Out of range:")
num=(int)(input("Enter the number:"))
start=(int)(input("Enter the start:"))
end=(int)(input("Enter the end:"))
check_range(num,start,end)
"""



