
print("Write a program to check if a given number is positive,negative, or zero")
n=int(input("enter a number"))
if n>0:
    print("the number is positive")
elif n<0:
    print("the number is negative")
elif n==0:
    print("the number is zero")
print("finding even and odd numbers")
n=int(input("enter a number"))
if n%2==0:
    print("the number is even")
else:
    print("the number is odd")


print("vote eligiability calculator")#vote eligiability calculator
age=int(input("enter your age__"))
if age>18:
    print("poii vote veii raa ungamma")
    if age>=80:
        print("fake vote veyyadhu babu")
    else:
        print("ok proceed")
elif age==18:
    print("aaguthava rendu nimishaluu")
    month=int(input("enter your birth month__"))
    if month<=5:
        print("you can vote")
    elif month>=12:
        print("enter valid month")
    else:
        print("you are not eligible for vote")
    
else:
    print(" babu pakkakiii velli aadukoo amma")


print("program to find the greatest of two numbers")
a=int(input("enter first number"))
b=int(input("enter second number"))
if a>b:
    print(a," is greater")
else:
    print(b,"is greater")

print("Print Pass if a student scores more than 40 marksotherwise, print Fail")
a=int(input("enter your marks"))
if a>=40:
    print("pass")
else:
    print("fail")

print("Write a program to display the day of the week based on a number input (1 for Monday, 2 for Tuesday, etc.).")
a=int(input("enter number"))
if a==1:
    print("monday")
elif a==2:
    print("tuesday")
elif a==3:
    print("wednesday")
elif a==4:
    print("thursday")
elif a==5:
    print("friday")
elif a==6:
    print("saturday")
elif a==7:
    print("sunday")
else:
    print("invalid input")


print("calculator operations")#calculator operations
x=int(input("enter first number"))
y=int(input("enter second number"))
z=input("enter symbol")
if z=='+':
    print(x+y)
elif z=='-':
    print(x-y)
elif z=='%':
    print(x%y)
elif z=='*':
    print(x*y)

elif z=='/':
    if y==0:
        print("zero division error")
    else:
        print(x/y)
    
else:
    print("enter valid choice")


print("display the name of a month based on the month number (1 for January, 2 for February, etc.).")
a=int(input("enter number"))
if a==1:
    print("jan")
elif a==2:
    print("feb")
elif a==3:
    print("mar")
elif a==4:
    print("april")
elif a==5:
    print("may")
elif a==6:
    print("june")
elif a==7:
    print("july")
elif a==8:
    print("aug")
elif a==9:
    print("sep")
elif a==10:
    print("oct")
elif a==11:
    print("nov")
elif a==12:
    print("dec")
else:
    print("invalid input")

l=['a','e','i','o'',u']
a=input("enter a string")
if a in l:
    print(a," is vowel")
else:
    print(a,"is consonant")

print("Check if a year is a leap year")
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")

print("Write a program to check if three sides length form a valid triangle.")
a=int(input("enter a value"))
b=int(input("enter b value"))
c=int(input("enter c value"))
if a==c==c:
    print("triangle is valid")
else:
    print("triangle is invalid")

print("enter a range to print natural numbers")
n=int(input("enter number:"))
sum=0
# while x>=0:
#     sum=sum+x
#     x=x-1
# print(sum)
# s=str(x)
# for i in s:
#     sum+=int(i)
# print(sum)
for i in range(1,n+1):
    sum+=i
print(sum)
print("Printing all even numbers between 1 and 50 using a while loop.")
x=0
y=50
while x<=y:
    print(x)
    x+=2

print("program to display the multiplication table of a given number. First 20")
x=int(input("enter a number"))
for i in range(20):
    print(x,"*",i,"=",x*i)

'''
# print("Reverse a number using a while loop")
# # x=int(input("enter a number"))
# # x=str(x)
# # print(x[::-1])
# n = int(input("Enter a number: "))
# rev = 0
# sum=0
# count=0
# while n!=0:
#     rev = rev * 10 + n % 10
#     count+=1
#     sum+=n % 10
#     n //= 10

# print("Reversed:", rev)
# print(count)
# print(sum)


# n=int(input('enter number'))
# s=0
# for i in range(n):
#     s+=i
# print(f'sum of {n} natural number:',s)


#ascii values-------------------------------------------------------------------------------->
#a-z=65-90
#A-Z=97-127
#0-9=48-57
print(ord('g'))
print(ord('C'))
print(chr(70))
print(ord('1'))
'''