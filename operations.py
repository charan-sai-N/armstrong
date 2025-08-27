# Arthematic operators--> //,*,+,-,%,**
# Assignment operators-->=,+=,-=,*=
# Relational operators--> <,>,>=,<=,!=,==
# logical operators--> and ,or,not
# Bitwise operators--> &,^,~,<<,>>
# Membership operatops--> in,not in
# Identity operators--> 
print("it follows BODMASS RULE",2+2*2+2)

a=10
print(a)
a-=5
print(a)
a*=5
print(a)
a/=5
print(a)
a//=5
print(a)
print('a2c' > 'ABC','abc' < 'abz',end="\n")#it gives output depends on ascii value of alphabets
l1=list(range(2,20,2))
if 3 in l1:
    print("yes")
else:
    print("no")


x=int(input ("enter number "))
b=bin(x)[2:]
print("binary number of",x,"is",b)
print("numerical number of",b,"is",int(b,2))

print("and operations")
print(True and False)#if any one of the condition is false among multiple conditions  the output is false
print(True and True)#if both conditions are true the output is true
print(2 and 3)#if the first number is true second number is printed
print(0 and 3)#if the first number is false the false number is printed
print('' and [3])
print("or operations")
print(2 or 3)# if the first number is true, directly it prints first number
print(3 or 2)
print('' or 3)#if the first number is false i goes to second number and it prints second number
