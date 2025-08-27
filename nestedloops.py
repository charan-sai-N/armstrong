
# # count=0
# # for i in range(1,11):
# #     for j in range(1,31):
# #         count+=1
# #         print("class",i,"roll",j)
# # print(count)
   
# # print("printing tables ")
# # for i in range(1,13):
# #     for j in range(1,21):
# #          print(i,"*",j,"=",j*i)
# '''
# print("it prints even classes")
# for i in range(1,11):
#     for j in range(1,31):
#         if j%2==0:
#             print("class",i,"roll",j)
        
#         or
        
# print("it prints even classes")
# for i in range(1,11):
#     if i%2==0:
#         for j in range(1,31):
#             print("class",i,"roll",j) 

# '''



# # print("it prints 3 divisible classes and 7 divisibles of row")
# # for i in range(1,11):
# #     if i%3==0:
# #         for j in range(1,31):
# #             if j%7==0:
# #                 print("class",i,"roll",j)


# # print("it prints class and roll using while loop")
# # i=1
# # while i<=10:
# #     j=1
# #     while j<=30:
# #         print("class",i,"roll",j)
# #         j+=1
# #     i+=1



# # i=1
# # while i<=10:
# #     if i%3==0:
# #         j=1
# #     while j<=30:
# #         if j%7==0:
# #             print("class",i,"roll",j)
# #         j+=1
# #     i+=1
    
# # n=10
# # for i in range(n,-1,-1):
# #     print(i*'*')
# # n=10
# # for i in range(n):
# #     print(i*'*')

# # n=10
# # for rows in range(n,-1,-1):
# #     for col in range(1,rows+1):
# #         print("*",end=" ")
# #     print()
# # print("next code")
# # n=10
# # for rows in range(1,n):
# #     for col in range(1,rows+1):
# #         print("*",end=" ")
# #     print()



# # n=4
# # for rows in range(1,n+1):
# #     for col in range(1,rows+1):
# #         print(col,end=" ")
# #     print()

# # n=10
# # for row in range(1,10+1):
# #     for col in range(1,row+1):
# #         print("*",end=" ")
# #     print()


# # n = 10
# # for row in range(1, n + 1):
# #     # Print leading spaces
# #     for space in range(n - row):
# #         print(" ", end="")
# #     # Print stars with space between them
# #     for col in range(row):
# #         print("* ", end="")
# #     print()

# print("prints even class and even roll")
# class2=2
# roll=1
# while class2<=5:
#     print("class",class2)
#     print("prints even class and even roll")
    
#     while roll<=10:
#         if roll%2==0:
#             print("class",class2,"roll",roll)
#         roll+=1
#     class2+=2
#     roll=1



n=10
for i in range(2,n):
    for j in range(2,i):
        if i%j==0:
            break
    else:
        print(i,end=" ")

print("\nnext code")
a=12
b=18
c=14
if a>b and a>c:
    print(a,"is bigger")
elif b>a and b>c:
    print(b,"is greater")
else:
    print(c,"is greater")

 