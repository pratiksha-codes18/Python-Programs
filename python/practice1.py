"""def check_range(num,strat,end):
    if strat<=num<=end:
        print("in the range")
    else:
         print("Out of range")

num=(int)(input("Enter the number:"))

start=(int)(input("Enter the start:"))

end=(int)(input("Enter the end:"))


check_range(num,start,end)

set1={1,2,33,4}

set2={54,2,4,56}
union=set1 | set2
print("the union of set is:",union)
difference=set1 - set2
print("the difference of set is:",difference)
symmetric_difference=set1 ^ set2
print("the symmetric difference of set is:",symmetric_difference)
intersection=set1 & set2
print("the intersection of set is:",intersection)


Tuple=(1,2,3,4,5,6,7,8)
fourth_element_front=Tuple[3]
fourth_element_back=Tuple[-4]
print(f"The fourth element from front is:{fourth_element_front},The fourth element from back is:{fourth_element_back}")




Tuple=(1,2,3,4,2,3)
repeated=[]
for i in Tuple:

    if Tuple.count(i)>1 and i not in repeated:
        repeated.append(i)
print(repeated)        


x={"key1":1,"key2":2,"key3":3}
y={"key1":1,"key2":3}

for key in x:
    if key in y and x[key]==y[key]:
         print(f"{key}:{x[key]} both present in x and y")


Tuple=(4,2,6,8,1,8,10)

result=tuple(sorted(Tuple))
print("Unsorted tuple:",Tuple)
print("Sorted tuple:",result)

def sum_to_n(number):

    total=0
    for i in range(number+1):
        total+=i
    return total
num=(int)(input("Enter the number:"))
print("the sum form 0 to",num,"is:",sum_to_n(num))


import itertools
data={1:["a","b"],2:["c","d"]}
values=data.values()
combinations=itertools.product(*values)
for combo in combinations:
    print(''.join(combo))


n=5
squares={}
for i in range(1,n+1):
    squares[i]=i*i
print(squares)    



sentence="This is just a test and i am just chilling for test"
words=sentence.split()
word_count={}
for  words in words:
    if words in word_count:
        word_count[words]+=1
    else:
        word_count[words]=1
print(word_count)        

from collections import Counter
string="Hello all"
result=Counter(string)
print(result)

string=input("Enter the string:")
string=string.lower()
vowels="aeiou"
if all(v in string for v in vowels):
        print("Accepted")
else:
        print("Not accepted")


string="pratiksha"
count=0
for i in string:

    count+=1
print("the length of string is:",count)    



n=(int)(input("How many numbers:"))
numbers=[]
for i in range(n):
    num=(int)(input("Enter the number:"))
    numbers.append(num)
new_list=list(set(numbers))
print(new_list)

 
n=(int)(input("Enter the number:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b


n=5
squares={}
for i in range(1,n):
    squares[i]=i*i
print(squares)    

string=input("Enter the string:")
string=string.lower()
vowels="aeiou"
if all(v in string for v in vowels):
    print("Accepted")
else:
     print("Not accepted")



n=(int)(input("Enter the number:"))
for n in range (2,n+1):
    is_prime=True
    for i in range(2,n):

        if(n%i==0):
            is_prime=False
            break
    if(is_prime):
        print(n)

Tuple=(int)(input("How many numbers:"))
numbers=[]

for i in range(Tuple):

   tuple1=(int)(input("Enter the number:"))
   numbers.append(tuple1)
new_tuple=tuple(numbers)
mid=len(new_tuple)//2
print("the first half:",new_tuple[:mid])
print("the second half:",new_tuple[mid:])

string=input("Enter the string:")
choice=input("type:'u' for uppercase and 'i' for lowercase")
if choice=='u':
    print("the uppercase:",string.upper())
elif choice=='l':
    print("The lowercase:",string.lower())
else:
    print("Invalid choice")

  

n=(int)(input("how many numbers:"))
numbers= set()
for i in range(n):
    num=(int)(input("Enter the number:"))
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
print("the set is:",li)

print("Maximum:",max_val)

print("Minimum:",min_val)

print("Sum:",total)
    


values=[]
for i in range(6):
    n=(int)(input("Enter the number:"))
    values.append(n)
if len(values)!=len(set(values)):

        print("Duplicates")
else:

        print("unique")
"""
area=lambda side:side*side
n=(float)(input("Enter the number:"))
print("The area of squarea is:",area(n))
