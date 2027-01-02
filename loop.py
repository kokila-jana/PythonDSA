#For loop using increment
'''for i in range(1,11,1):
    print(i)'''

#For loop using decrement
'''for i in range(10,0,-1):
    print(i)'''

#For loop using increment
'''for i in range(1,11):
    print(i)'''

#For loop using increment
'''for i in range(11):
    print(i)'''

'''add=0
for i in range(1,11):
    add+=i
print(add)
'''

'''add=1
for i in range(1,6):
    add*=i
print(add)'''

'''a=int(input("Enter"))
fact=1
for i in range(1,a+1):
    fact*=i
print(fact)'''

#To find divisor of the given number
'''a=int(input("Enter"))
for i in range(a,0,-1):
    if a%i==0:
        print(i)'''


#To  count the divisors of the given number
#Prime number
'''a=int(input("Enter"))
count=0
for i in range(a,0,-1):
    if a%i==0:
        count+=1
print(count)
if count==2:
    print("Prime number...")
else:
    print("not prime number")
'''
#Nested for loop
'''for i in range(1,5):#outer loop ,Row
    for j in range(1,i+1):#inner loop,Column
        print("*",end="  ") 
    print()
'''
'''a=97
for i in range(1,8):#outer loop ,Row
    for j in range(1,i+1):#inner loop,Column
        print(chr(a),end="  ")
        a+=1
        if a>122:
            a=97
    print()'''

'''for i in range(1,5):
    for j in range(1,5):
        print("*",end=" ")
    print()'''

'''
while loop syntax
initialization
while condition:
        #block
        step(assignment operator)
'''
#while loop using increment
'''a=1
while a<=10:
    print(a)
    a+=1'''

#while loop using increment
'''a=10
while a>=1:
    print(a)
    a-=1
'''

#while loop using increment
'''a=1#1
while a<=10:#2
    a+=1#3
    print(a)#4
'''
'''
    1        2              3            4
    a=1   1<=10 a=1+1=2    2
    a=2   2<=10 a=2+1=3    3
    .
    .
    .
    a=10 10<=10 a=10+1=11  11
    a=11 11<=10(False)
'''

#while using inifinity
'''a=1
while True:
    print(a)
    a+=1'''

'''a=1
while a<=10:
    print(a)
'''

#factorial
'''a=int(input("Enter"))
fact=1
i=1
while i<=a:
    fact*=i
    i+=1
print(fact)
'''

#Reverse a number
#123-->321
'''
123  3-->1 th  2->10th  1->100th
321
'''
a=int(input("Enter"))
b=0
while a>0:
    c=a%10
    b=b*10+c
    a=a//10
print(b)
