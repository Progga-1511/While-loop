for i in range(1,5):
    print(i)

i=1
while i<5:
    print("While loop:",i)
    i=i+1

num=int(input("Enter a number: "))
while num>0:
    print("Number is: ",num)
    num=num-1
#even number using while loop
i=2
while i<=10:
    print("even number: ",i)
    i=i+2

#sum of numbers
n=int(input("Enter a number: "))
sum=0
i=1
while i<=n:
    sum=sum+i*i
    i+=1
print("Sum: ",sum)

n1=int(input("Enter a number: "))
rev=0
while n1>0:
    rev=rev*10+n1%10
    n1=n1//10
print("Reversed: ",rev)

num1=int(input("Enter a number: "))
sum1=0
temp=num1
while temp>0:
    digit=temp%10
    sum1+= digit**3
    temp//=10
if num1==sum1:
    print(num1,"It is an Armstrong number.")
else:
    print("It is not an Armstrong number.")
