# _1=int(input("first number nokku"))
# _2=int(input("second number nokku"))
# print(_1**_2)
# print(_1//_2)
# print(_1/_2)
# print(_1+_2)
# print("pola adhiri pola")

# print("type conversion")

# x=3.14
# x=int(x)
# x=float(x)
# x=complex(x)
# print(x)

# y='kalki'
# z=''
# print(bool(y)) #string vunte true output vastadhi
# print(bool(z))#empty value vunte false value vastadhi

# print("reversing an integer")
# x=int(input ("enter number "))
# y=str(x)
# y=y[::-1]
# print(int(y))

# print("enter a range to print natural numbers")
# n=int(input("enter number:"))
# sum=0
# i=0
# while n>=0:
#     sum=sum+i
# print(sum)



# print("python program to print prime numbers")
# for num in range(2,30):
#     for i in range(2, num):
#         if num % i == 0:
#             break
#     else:
#         print(num)



# a='hello vasu hello 123456iklak'
# print(a[::-1])

# b=123456789
# b=str(b)
# print(b[::-1])

# num=123456789
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# print(rev)

# num = 123456789
# rev = 0

# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num = num // 10

# print(rev)

a='hello vasu hello iklak'
out=0
ind=(len(a))-1
while ind>=0:
    out=a[ind]
    print(out,end=" ")
    ind-=1

n=10
i=1
while i>=10:
    print(n,"*",i,"=",n*i)
    i+=1