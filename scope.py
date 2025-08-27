'''
local variable
enclosed variable
global variable
built in variable'''

#if we need to use global variable in a function use 'global' keyword.
num1=10
def class2():
    global num1
    num1=20
    print(num1)
class2()
print(num1)


