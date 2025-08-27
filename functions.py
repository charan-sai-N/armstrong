#two types of aurgments
#.1.positional aurgments eg(5,6) used in function definition
#.2.keyword aurgments eg(a=5,b=6) used in function call
#default aurgment eg(a,b=6) used in function call
#- if we dont enter b value,by default b value is taken as 6.
#-only second variable can be declared as default aurgment
#arbitary aurgments
## if we use star symbol in second variable, we can able to assign multiple values to a variable 
# #def kalki(a,*b): ,  print("add",a+sum(b))  ,  kalki(2,3,3)
# arbitary values are stored in tuple data type so we used 'sum' datatype
## keyword Arbitary aurgments- 'kargs' is used behalf of declaring another variable like 'b'.
#we use '**' to declare KAA.
#values is stored in dictionary format
#eg for KAA
# def power(**kargs):
#     print(kargs)
# power(charan=33,sai=44,bhavs=66,bhavs2='bhavs',praveen='patel')




# def kalki(a,*b):
#     print("add",a+sum(b))
#     print("sub",a-sum(b))
#     print("mul",a*sum(b))
#     if b==0:
#         print("invalid format")
#     else:
#         print("div",a/sum(b))
# kalki(2,3,3)
# kalki(4,3,4,5)
# kalki(2,3,4,5)
# kalki(9,2,3,4,5,9)





def power(n=5):
    i=1
    while i<=10:
        print(n,"X",i,"=",n*i)
        i+=1
power(2)
power(3)
power(4)
power(9)


def power(n):
    for i in range(1,11):
        print(n,"X",i,"=",n*i)
power(5)
power(6)
power(12)




########## return function
#any function without return statement is known as void function
#after return statement function call is ended
# print("return........ operations")

# def sub(x,y):
#     return(x-y)
# print(sub(20,9))

# def add(a,b):
#     return(a+b,a-b,a*b,b**2)#we can use multiple formats in a single return statement,output is in tuple format
# print(add(1,2))
# print(add(1,12))
# print(add(1331,2))
# print(add(12,2))


# print("printing even and odd using return statement")
# def retro(n):
#     if n%2==0:
#         return "even"
#     else:
#         return "odd"
# print(retro(33)) #gives output as odd
# print(retro(32))#gives output as even
