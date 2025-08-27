#palindrome bus ticket
a=input("enter string ticket number: ")
b=a[::-1]
if len(a) < 10:
    if a==b:
        print("Lucky Ticket")
    else:
        print("Not Lucky")
else:
    print("invalid ticket")



n=int(input("enter a number to print square root up to n: "))
sum=0
for i in range(n+1):
    sum=sum+(i**2)
print(sum)




while True:
    treasure=33
    a=int(input("enter your choice: " ))
    if treasure!=a:
        print("try again")
    else:
        print("treasure found")
        break


for i in range(1,500+1):
    print(i**2,end=" ")

n=int(input("enter a number: "))
for i in range(1,n+1):
    if 0<i<1000:
        print(i**3)
