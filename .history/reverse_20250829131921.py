number=int(input("enter a number to reverse it: "))
while number:
    digit=number%10
    number=number // 10
print(digit)