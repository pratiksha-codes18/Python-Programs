num=int(input("Enter the number:"))
sum=1

for i in range(1,num+1):
    sum*=i
    i+=1
print("Sum of natural number is:",sum)        