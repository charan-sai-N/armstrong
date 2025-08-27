# def sum(a,b):
#     return (a+b)
# a=int(input("enter number 1: "))
# b=int(input("enter number 2: "))
# print(sum(a,b))


# def sqrt(a):
#     return a**2
# a=int(input("enter number to print square root: "))
# print(sqrt(a))


# def even_odd(a):
#     if a%2==0:
#         return 'even'
#     else:
#         return 'odd'
# a=int(input("enter number to check even or odd: "))
# print(even_odd(a))


# def fact(a):
#     fact=1
#     for i in range(1,a+1):
#         fact=i*fact
#     return fact
# print(fact(5))


# def max_num(a,b,c):
#     if a>=b and a>=c:
#         return 'A is greater'
#     elif b>=c and b>=c:
#         return "B is greater"
#     else:
#         return "C is greater"
# a=int(input("enter number 1: "))
# b=int(input("enter number 2: "))
# c=int(input("enter number 3: "))
# print(max_num(a,b,c))


# def vowels(string1):
#     a=['A','E','I','O','U','a','e','i','o','u']
#     count=0
#     for i in string1:
#         if i in a:
#             count+=1
#     return count
# string1=input("enter a string to count vowels in it: ")
# print(vowels(string1))




# def list_sum(a):

#     sum=0
#     for i in a:
#         sum=sum+i
#     return sum
# a = list(map(int, input("Enter numbers separated by comma: ").split(",")))
# print(list_sum(a))



# def reverse(a):
#     return a[::-1]
# a=input("enter a string to reverse it: ")
# print(reverse(a))

# text = input("Enter a string: ")
# reversed_str = ""

# for char in text:
#     reversed_str = char + reversed_str  # Prepend each character

# print("Reversed string:", reversed_str)





# def palindrome(a):
#     b = a[::-1]
#     if a == b:
#         print(f"{a} is palindrome")
#     else:
#         print(f"{a} is not palindrome")

# a = input("enter a string to find palindrome or not: ")
# palindrome(a)



# def even_odd(a):
#     sum=0
#     for i in a:
#         if i%2==0:
#             sum=sum+i
#     return sum
# a = list(map(int, input("Enter numbers separated by comma: ").split(",")))
# print(even_odd(a))

# from math import *
# def circle(radius):
#     return (f'radius of circle ={pi * (radius**2):.2f}')     # prints last 2 decimal places
# radius=int(input("enter radius of a circle: "))
# print(circle(radius))

# def length(a):
#     count=0
#     for i in a:
#         count+=1
#     return count
# a=input("enter a string to find its length: ")
# print(length(a))



# def average(*kargs):
#     sum=0
#     for i in a:
#         sum=sum+i
#         b=len(a)
#     return sum//b

# a=list(map(int,input("enter values separated by commas: ").split(",")))
# print(average(a))


# triangle formation check..........................................................
def triangle(a,b,c):
    l1=[]
    l1.extend([a,b,c])
    l1=sorted(l1)
    #l1.sort(reverse=True)  sorts in place, largest first
    print(l1)
    if (l1[0]**2) + (l1[1]**2) == (l1[2]**2):
        return "it forms right angled triangle"
    else:
        return "doesn't form right angled triangle"
print(triangle(5,4,3))



















