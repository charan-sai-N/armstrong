#printing even numbers and odd numbers
print(list(range(2,56,2))) #even
print(list(range(1,56,2)))#odd
print(list(range(12,200,12))) #multiples of 12
print(list(range(15,100,15))) #multiples if 3 and 15



#set 8-7-25
print("set")
c=[1,2,3,4,45,6,2,3,346,7,889,7,29]
a={1:'c',2:'h',3:'a'}
b={533,1,2,3,4,5,6,7,8,9,1,2,3,4,5}
print(type(a),type(b))
print(type(b),b,len(b))
x=set(c)#converting list in to set to remove duplicates
print(list(x))#converting set in to list to remove duplicates



#boolean
print("boolean")
a=[1,2,3,4,5,6,7,8,9]
b=[3,4,5,6,7,8]
print(a in b)
print(a is b)
print(a not in b)

#none
print("none")
a=None
print(type(a))

'''
3 types of naming variables
pascal---> CharanSaiPython  - initial letter should be capital
camel--->charanSaiPython   - initial letter should be small and remaining starting letters should be capital
snake--->charan_sai_python  -uses underscore
'''

# SAI=533  if a variable is declared in capital letters it should be treated as constant value

print("BODMAS",2+2*2+2)

a=int(input("enter"))
for i in range(11):
    print(a,"*",i,"=",a*i)