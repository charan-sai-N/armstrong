
#PRODUCT OF DIGITS OF A NUMBER EXAMPLE 123 OUTPUT=6
l=input("enter a number")
prod=1
for i in l:
    prod=prod*int(i)
print(prod)

#SUM OF DIGITS OF A NUMBER EXAMPLE 12322 OUTPUT=10
l=input("enter a number")
total=0
for i in l:
    total+=int(i)
print(total)
#WAP PRINT COUNT THE EVEN ODD NUMBERS 1 TO 10
l=[1,2,3,4,5,6,7,8,9,10]
even=0
odd=0
for i in l:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print('Count of even numbers is',even)
print('count of odd numbers is',odd)

#WAP take a list add the that number
l=[1,4,6,3,8]
total=0
for i in l:
    total=total+i
print("Result after adding all the list elements is",total)

print("python program po print prime numbers")
for num in range(2, 101):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)

