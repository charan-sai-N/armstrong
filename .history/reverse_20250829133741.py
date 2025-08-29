# number=int(input("enter a number to reverse it: "))
# count=0
# sum=0
# while number >0:
#     digit=number%10
#     print(digit)
#     number=number // 10
#     count+=1
#     sum=sum+digit
# print("count of the numbers is",count)
# print("sum of the numbers is",sum)

number = input("Enter a number to reverse it: ")
reverse = ''
for i in number:
    reverse =int(i) + int(reverse)
print("Reversed number:", reverse)
