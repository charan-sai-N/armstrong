# a=int(input("enter first number"))
# b=int(input("enter second number"))
# if a>=b:
#     print(a)
# else:
#     print(b)


# age=int(input("enter your age"))
# if age>=18:
#     print("Eligible to vote")
# else:
#     print("not Eligible")

'''marks=int(input("enter marks"))
if marks>=90 and marks<=100:
    print("grade A")
elif marks<=89 and marks>=75:
    print("grade B")
elif marks<=74 and marks>=60:
    print("grade c")
elif marks<=59 and marks>=40:
    print("grade d")
else:
    print("Fail")'''


# year = int(input("Enter a year: "))
# if year % 400 == 0 and (year % 100 != 0 or year % 4 == 0):
#     print("Leap year")
# else:
#     print("Not a leap year")

'''n1=float(input("enter a number"))
if n1>40 and n1%7==0:
    print(n1**2)
else:
    print("conditions not saticified")'''

# print(9^7)
# print(bin(9)[2:])
# print(bin(7)[2:])
# v1="1110"
# print(int(v1,2))

vasu="charan_usha vasu power kalki"
# print(vasu[::-1])
# # print(vasu[-1:-20:1])
# print(vasu[10: :-1])
# print(vasu.replace("charan","vasu"))
# print(vasu.split())   
# print(vasu.count("k"))
# print(vasu.startswith("k"))
# print(vasu.find("m"))
# print(vasu.index("m"))

# print(vasu.upper())
# print(vasu.lower())

for prime in range(2,30):
    for i in range(1,prime):
        if prime % i == 0:
            break
    else:
        print(prime)

prime1=[]
num1=int(input("enter last range of prime number"))
for prime in range(2,num1):
    for i in range(2,prime):
        if prime % i == 0:
            break
    else:
        prime1.append(prime)
print(prime1)
a=int(input("enter index number"))
# for a in range(prime1):
#     print("valid input")
# else:
#     print("invalid input")
b=prime1[a]
b= int(b)
while b>10:
    b=sum(int(digit) for digit in str(b))
print(b)



