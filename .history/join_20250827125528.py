# char=input(("enter numbers separated by commas: "))
# num=char.split(",")
# num=",".join(num)
# print([num],type(num))

# numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
# print(numbers)



a,b,c,d=map(int,input("enter a number separated by commas: ").split(","))
print(a,b,c,d,sep='\n')
a,b,c,d=list(map(int,input("enter a number separated by commas: ").split(",")))#gives output on a list format
print([a,b,c,d])

# l1=[1,2,3,4,5]
# l2=l1
# l2[1]=10
# print(l1,l2)