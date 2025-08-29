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
for i in str(number):
    reverse=reverse(''.join(reverse+int(i)))
print(reverse)
