# #printing prime numbers..........................
# #code1........................................
# n=int(input("enter a number to check number is prime or not: "))
# count=0
# for i in range(1,n+1):
#     if n % i ==0:
#         count+=1
# if count ==2 :
#     print("number is prime")
# else:
#     print("not prime")


# #code2......................................................
n=int(input("enter a number to check number is prime or not: "))
for i in range(2,n):
    if n % i ==0:
        print("not a prime")
        break
else:
    print("is prime")



n = int(input("Enter range: "))

for num in range(2, n+1):
    flag = 0
    for i in range(2, num):
        if num % i == 0:
            flag = 1
            break
    if flag == 0:
        print(num, end=" ")

# #code3........................................................
# n=int(input("enter a number to check number is prime or not: "))
# testing=True
# for i in range(2,n):
#     if n % i ==0:
#         testing=False
#         print("not a prime")
#         break
# if testing== True:
#     print("is prime")




# #code4.............................................
# def prime(num):
#     if num<=1:
#         return 'not prime'
#     for i in range(2,num):
#         if num%i==0:
#             return 'not prime'
#     return 'prime'
# num=int(input("enter a number to check number is prime or not using function: "))
# print(prime(num))


#code5........................................................

# def prime(num):
#     if num<=1:
#         return 'not prime'
#     for i in range(2,num // 2 +1):
#         if num % i == 0:
#             return 'not prime'
#     return 'prime'
# num=int(input("enter a number to check number is prime or not using function: "))
# print(prime(num))



# correct_password = "admin123"
# attempts = 3

# while attempts > 0:
#     password = input("Enter password: ")
#     if password == correct_password:
#         print("Login successful ✅")
#         break
#     attempts -= 1
#     print("Wrong password!")





    