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

number=int(input("enter a number to reverse it: "))
reverse=0
while number >0:
    digit=number%10
    reverse=reverse*10 +digit
    number=number // 10
print(reverse)



























number = input("Enter a number to reverse it: ")
reverse = ''
for i in number:
    reverse = i + reverse
print("Reversed number:", reverse)
