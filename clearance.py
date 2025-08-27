#1
# x=input("ente numbers to print sum of it:")
# sum=0
# for i in x:
#     sum=sum+int(i)
# print(sum)


#2
# y=input("enter a number to revere a number: ")
# # y=str(y)
# print(y[::-1])
  

# y=1234567890
# rev=0
# while y:
#     digit=y%10
#     rev=rev * 10 + digit
#     y=y//10
# print(rev)


# #3
# n=int(input("ente a number to print factorial: "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)


# a=input("enter a value or string to print middle value: ")
# num=(len(a)-1)/2
# num2=(len(a)-1)//2
# if num%2==0:
#     print(a[num2])
# else:
#     print(a[num2]+a[num2+1])


# a=input("enter a value or string to print middle value: ")
# b=len(a)
# mid=b//2
# if b%2==0:
#     print(a[mid-1]+a[mid])
# else:
#     print(a[mid])


#next
# x=input("enter a number: ")
# first=int(x[0])
# last=int(x[-1])
# middle=x[1:-1]
# print(middle)
# sum=first+last
# sum2=0
# for i in middle:
#     sum2=sum2+int(i)
# if sum2==sum:
#     print("equal")
# else:
#     print("not equal")


#next
# x=input("enter a number to check first and last numbers are greater than middle numbers: ")
# first=int(x[0])
# last=int(x[-1])
# middle=x[1:-1]
# for i in middle:
#     i=int(i)
#     if first >i and last>i:
#         print("true")
#         break

# else:
#     print("false")

#next
#program to print the vowels in the given string in reverse order
# x=input("enter string: ")
# vowels=['a','e','i','o','u','A','E','I','O','U']
# reverse=[]
# for i in x:
#     if i in vowels:
#         reverse.append(i)

# print(''.join(reverse[::-1])) # joins the elements of a list into a single string, without any separator.


# x=input("enter string: ")
# vowels=['a','e','i','o','u','A','E','I','O','U']
# reverse=[]
# for i in x:
#     if i in vowels:
#         reverse.append(i)
# y=set(reverse)
# print(''.join(y))



# program to print the string after removing the duplicate characters  in the string.
# x=input("ente a string: ")
# unique=''
# for i in x:
#     if x.count(i)==1:
#         unique=unique+i
# print(unique)



#program to convert all the upper case letters in the given string to  lower case letter and vice versa. 
# x=input("ente a string: ")
# for i in x:
#     if i==i.upper():
#         print(i.lower(),end='')
#     elif i==i.lower():
#         print(i.upper(),end='')


#program to print all the Upper case letters in the string in reverse  order and then followed by the lower case letters .
# x=input("enter a string: ")
# order=[]
# order2=[]
# for i in x:
#     if i==i.upper():
#         order.append(i)
#     else:
#         order2.append(i)
# print(''.join(order+order2))





# Largest Element in an Array
# a=[9,12,4,5,6,7,7,8,6,4,3,12,1,133,4,6,33]
# print(max(a))
# # num=a[0]
# # for i in a:
# #     if i>num:
# #         num=i
# # print(num)
# # #2
# a.sort()
# print("first largest=",a[-1],"second largest=",a[-2],"lowest number=",a[0])


# #sum of numbers in a list using functions
# def tsum(a):
    
#     sum=0
#     for i in a:
#         sum=sum+i
#     return sum
# a=[9,12,4,5,6,7,7,8,6,4,3,12,1,133,4,6,33]
# result=tsum(a)
# print(result)


# #sum of numbers in a list
# a=[9,12,4,5,6,7,7,8,6,4,3,12,1,133,4,6,33]
# sum=0
# for i in a:
#     sum=sum+i
# print(sum)


# #Write a function to remove duplicate values from an array. 
# a=[1,2,3,4,5,6,7,8,9,7,5,1]
# a1=[]
# for i in a:

#     if i not in a1:
#         a1.append(i)
# print(a1)
#Write a function to check if an array is sorted in ascending  order.  

# a=[1,2,3,4]
# if a==sorted(a):
#     print("true")
# else:
#     print("false")



#Write a function to reverse the elements in an array.
# a=[1,2,3,4,5,6,7,8,9,7,5,1]
# print(a[::-1])

# def sort(a):
#     return a[::-1]
# a1=[1,2,3,4,5,6,7,8,9,7,5,1]
# print(sort(a))


#Write a function that removes all falsy values from an array.  Falsy values include false, 0, "", null, undefined.

values = [0, '', None, False, [], {}, 5, 'hello', [1, 2]]

for v in values:
    if v:
        print("true",v)
    else:
        print("false",v)


#Write a function to find the unique elements in an array  (elements that appear only once). 
a=[1,2,3,4,5,6,7,8,9,7,5,1]
a1=[]                                            #Input: [1, 2, 2, 3, 4, 4, 5] 
for i in a:                                         #Output: [1, 3, 5]
    if i not in a:
        a1.append(i)
    elif i in a:
        continue
print(a1)
        

