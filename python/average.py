#average
numbers=(20,30,15,5)
result=sum(numbers)/len(numbers)
print("the average of numbers is:",result)
#check the number is duplicate or not
values=[]
for i in range(6):
    num=(input("Enter the number:"))
    values.append(num)
if len(values)!=len(set(values)):
            print("DUPLICATES")
else:
                print("All UNIQUE")
                
                #check the number is within range
import sys
if len(sys.argv)!=2:
    print("please provide one integer as command line argument:")
else:
    try:
        value=int(sys.argv[1])
        if 1<=value <=50:

            print("OK")
        else:
             print("Out of range")
             
    except ValueError:
                     print("invalid input")
