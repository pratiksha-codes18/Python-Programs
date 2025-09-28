"""def is_in_range(num,start,end):
    if start<=num<=end:

        return True
    else:
        return False
num=(int)(input("Enter the number:"))
start=(int)(input("Enter the number:"))
end=(int)(input("Enter the number:"))

if is_in_range(num,start,end):
    print("number is in the range")
else:
    print("Number is out of range")

set1={1,2,3,4}
set2={3,4,8,6}
difference=set1-set2
print("the set difference is:",difference)
union=set1 | set2
print("the set union is:",union)
intersection=set1 & set2
print("the set intersection is:",intersection)
symmetric_difference=set1 ^ set2
print("the symmetric diiference is:",symmetric_difference)


tuple1=(1,2,3,4,5,6,7,8,9,10)
fourth_th_element_front=tuple1[3]
fourth_th_element_back=tuple1[-4]
print(f"the 4 th element from ron is:{fourth_th_element_front},4 th element from back is:{fourth_th_element_back}")

set1={1,2,3,4}
set2={1,2,3,4}
if set1==set2:
    print("the sets are equal")
else:
    print("the sets are not qequal")

difference=set1-set2
print("the set difference is:",difference)
union=set1 | set2
print("the set union is:",union)
intersection=set1 & set2
print("the set intersection is:",intersection)
symmetric_difference=set1 ^ set2
print("the symmetric diiference is:",symmetric_difference)
 

tuple1=(1,2,3,4,3,4,6,7)
repeated=[]
for i in tuple1:
    if tuple1.count(i)>1 and i not in repeated:
        repeated.append(i)
        
print("repeated items:",repeated)



x={'key1':1,'key2':2,"key3":3}
y={"key1":2,"key2":3}
for key in x:
    if key in y and x[key]==y[key]:
        print(f"{key}:{x[key]} is present in both x and y")
    


T=(4,2,6,8,1,8,10)
result=tuple(sorted(T))
print(result)

def sum_to_n(n):
    total=0
    for i in range(0,n+1):
            total+=i

    return total

num=(int)(input("enter the number"))
result=sum_to_n(num)          
print("the  sum from o to",num,"is:",result)



import itertools
data={1:['a','b'],2:['c','d']}
values=data.values()
combinations=itertools.product(*values)
for combo in combinations:
    print(''.join(combo))



set1={12,3,1}
result=(max(set1))
print("the maximum value in set:",result)
result1=(min(set1))
print("the minimum of value in set:",result1)



n=5
squares={}
for x in range(1,n+1):
    squares[x]=x*x
print(squares)

set1={1,2,3,4,5}
average=sum(set1)/len(set1)
print("the aversege of set is:",average)


x={"key1":1,"key2":2,"key3":3}

y={"key1":1,"key2":2}
for key in x:
    if key in y and x[key]==y[key]:

        print(f"{key}:{x[key]} present in both x and y")
    

sentence="Pratiksha are you ok Pratiksha wha t wha t"

words=sentence.split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word]+=1
    else:
        word_count[word]=1
        
print(word_count)

def area_square(side):
    return side*side
n=(int)(input("enter your number:"))
result=area_square(n)
print("the area of square is:",result)

from collections import Counter
string="Hello all"
result=Counter(string)
print(result)

text="pratiksha"
text=text.lower()
vowels="aeoiu"
if all(vowel in text for vowel in vowels):
     print("the string contains all vowel:")
else:
      print("the string not contains all vowel:")


n=(int)(input("Enetr the number:"))
rev=0
while n>0:
   rem=n%10
   rev=rev*10+rem
   n//=10
print("the reverse of number is:",rev)   

string="pratikhs"
count=0
for i in string:
    count+=1

print("the length of string is:",count)


n=int(input("How many number?"))
numbers=[]
for i in range(n):
    num=int(input("Enter the number:"))
    numbers.append(num)

unique=list(set(numbers))
print("all uni:",unique)


n=(int)(input("Enter the number:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b
    

n=5
squares={}
for i in range(1,n+1):
    squares[i]=i*i
print(squares)    
 

n=(int)(input("Enter how many numbers?"))
numbers=[]
for i in range(1,n):
    num=input("enter number:")
    numbers.append(i)
my_tuple=tuple(numbers)
print("Tuple:",my_tuple)
print("maximum:",max(my_tuple))
print("Minimum:",min(my_tuple))
print("Sum:",sum(my_tuple))

n=(int)(input("Enter the number:"))

for n in range(2,n+1):
    is_prime=True
    for i in range(2,n):
        if(n%i==0):
            is_prime=False
            break
    if is_prime:
         print(n)


string=(input("Enter the string:"))
if(string==string[::-1]):
   print(f"{string} is palindrome")
else:
    print(f"{string} is not palindrome")

n=(int)(input("Enter the number:"))
sum1=0
while n>0:
    rem=n%10
    sum1+=rem
    n//=10
print("the sum of number is:",sum1)    

n=(int)(input("Enter the number:"))
a,b=0,1
for i in range(1,n+1):
    print(a,end=" ")
    a,b=b,a+b

n=(int)(input("how many numbers:"))
numbers=[]
for i in range(n):
    num=(int)(input("Enter the numbers:"))
    numbers.append(num)
num_tuple=tuple(numbers)
mid=len(num_tuple)//2
print("first half:",num_tuple[:mid])
print("second half:",num_tuple[mid:])

text=input("Enter the text:")
choice=input("Type 'u' for uppercase and 'l' for lowercase:")
if choice=='u':
    print("Uppercase:",text.upper())
elif choice=='l':
    print("Lowercase:",text.lower())
else:
    print("Invalid choice")


n=(int)(input("Enter the number"))



for n in range(2,n+1):
    is_prime=True
    for i in range(2,n):
        if(n%i==0):
             is_prime=False
             break
    if (is_prime):
         print(n)


n= (int)(input("Enter the number:"))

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
print("set:",numbers)
print("MAximum:",max_val)
print("Minum:",min_val)
print("Sum:",total)


str1="general12"
str2="ka"
str3="k"
print(str1[:2]+str1[-2:] if len(str1)>=2 else "empty string")
print(str2[2:]+str2[-2:] if len(str2)>=2 else " ")
print(str3[2:]+str3[-2:] if len(str3)>=2 else "empty string")

values=[]
for i in range(6):
    num=input("Enter the number")
    values.append(num)
if len(values)!=len(set(values)):
        print("DUPLICATES")
else:
    print("UNIQUE")


tuple1=(1,2,4,3)
a,b,c,d=tuple1
print("a=",a)
print("b=",b)
print("c=",c)
"""
