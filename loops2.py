#ascii values-------------------------------------------------------------------------------->
#a-z=97-122
#A-Z=65-90
#0-9=48-57
#ascii value for space is 32
# print(ord('g'))
# print(ord('C'))
# print(chr(70))
# print(ord('1'))
# print("operations")
# x='hello kAlki'
# for i in x:
#     if i.isupper():
#         print(i, "upper")
#     elif i.islower():
#         print(i, "lower")
#     else:
#         print(i, "not a letter")

print("---------prints lower case in to upper case and upper case in to lower case------->")
# x = 'charanKALKI'
# for i in x:
#     if 65 <= ord(i) <= 90:
#         print(i,"upper",i.lower())
#     elif 97 <= ord(i) <= 122:
#         print(i,"lower",i.upper())
#     else:
#         print(i,"not a letter")
# print("--------------it prints only capital letters in a string----------->")
# x='charanKALKI'
# for i in x:
#     if  65<=ord(i)<=90:
#         print(i)
# print("----------------prints next letter to capital letter------------------->")
# x = 'charanKALKI'
# for i in x:
#     if 'A' <= i <= 'Z':
#         z=chr((ord(i)+1))
#         print(z)
#     else:
#         print(i,"is lower case")
# print("----------converts lower case in to upper case-------------->")
# x = 'charanKALKI'
# for i in x:
#     if 'a' <= i <= 'z':
#         z=chr(ord(i)-32)
#         print(i,z)
#     else:
#         print(i,"is already upper case")
# print("it prints only special characters")
# x="HEllo*+-@#$%^!power"
# for i in x:
#     if 65<=ord(i)<=90:
#         pass
#     elif 97<=ord(i)<=122:
#         pass
#     else:
#         print(i)


# x=int(input("enter a number to print factorial__"))
# fact=1
# for i in range(1,x+1):
#     fact=fact*i
# print(fact)
# n=int(input("enter a number to print factorial__"))
# fact1 = 1
# while n > 0:
#     fact1 *= n
#     n -= 1
# print("Factorial is:", fact)



# x=int(input(" factorial number nokku"))
# fact=1
# for i in range(1,x+1):
#     fact=fact*i
# print(f"factorial of {x} is {fact:>20}")


# x=input(" enter a string")
# for i in x:
#     if i.isupper():
#         print(i, "upper")
#     elif i.islower():
#         print(i, "lower")
#     else:
#         print(i, "not a letter")
print("prints capital A to Z")
i=65
while i<=90:
    print(chr(i),end=" ")
    i+=1



print("\nprints small letters a to z")
i=97
while i<=122:
    print(chr(i),end=" ")
    i+=1


n=int(input("\nenter a number to print a range of addition using while loop__"))
plus = 0
while n > 0:
    plus += n
    n -= 1
print(plus)


n=int(input("\nenter a number to print a range of addition using for loop__"))
add=0
for i in range(0,n+1):
    add=add+i
print(add)

n=int(input("\nenter a number to print a range of addition using while loop__"))
plus = 0
i=1
while i<=n:
    plus=plus+i
    i+=1
print(plus)