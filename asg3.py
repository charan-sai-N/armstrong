# print("Check if a year is a leap year")
# year = int(input("Enter a year: "))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("Leap year")
# else:
#     print("Not a leap year")


# def even_odd(n):
#     return ('even'if n%2==0 else 'odd')
# print(even_odd(8))



# def greater(a,b):
#     return (a if a>=b else b)
# x=int(input("enter 1st number"))
# y=int(input("enter 2nd  number"))
# print(greater(x,y))



# def greater(a,b):
#     return (a if a>b else 'both are equal' if a==b else b)
# x=int(input("enter 1st number"))
# y=int(input("enter 2nd  number"))
# print(greater(x,y))


#sorting a list and printing second largest number
a=int(input("enter 1st number"))
b=int(input("enter 2nd number"))
c=int(input("enter 3rd number"))
l1=[]
l1.extend([a,b,c])
#l1.sort(reverse=True) print list in descending order
l1.sort() #print list in ascending order
print(l1[1])

#cacculator operations using functions
# def calci(num1,num2,symbol):
#     # symbol=symbol.upper()
#     if symbol in ['+','ADD']:
#         return (num1+num2)
#     elif symbol in ['-','SUB']:
#         return (num1-num2)
# n1=int(input("enter 1st number: "))
# n2=int(input("enter 2nd number: "))
# sym=input("enter symbol: ").upper()
# print(calci(n1,n2,sym))

a=int(input("enter 1st number"))
b=int(input("enter 2nd number"))
c=int(input("enter 3rd number"))
if a>b and a>c:
    if b>c:
        print(b)
    else:
        print(c)
elif b>a and b>c:
    print(b,"is greater")
else:
    print(c ,"is greater")




