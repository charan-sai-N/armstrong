'''
a='charan_kalki is A good BOY'
print(a.upper())#ee statement smaller case nii upper case loo ki convert chestadhi
print(a.lower())#ee statement upper case nii lower case loo kii convert chestadhi
print(a.endswith("Y")) #ee statement manam ichina character thoo data end avvutundha leda ani check chestadhi
print(a.endswith("a"))# true or false format loo istadhi output
print(a.startswith("1"))#ee statement manam ichina character thoo data start avvutundha leda ani check chestadhi
print(a.replace("1","533"))#ee statement thoo data nii replace chestam old value ,new value iatam syntax looo
print(a.find("o"))#ichina character data loo vunte dani number istadhi.ookavela aha value lekapothe return loo -1 return chestadhi
print(a.find("x"))
print(a.index("A"))#ee statement kuda character finding kosam use chestam vunte  value istadhi lekapothe substring not found ani istadhi
print(a.count("a")) #ooka character enni sarlu repeat ayendhii ani cheptadhi
print(a.removeprefix("1"))#prefix loo ooka data iste aha data remove chestadhi
print(a.removesuffix("BOY"))#suffix loo ooka data iste aha data remove chestadhi
print(a.split())#string data nii list loo kii convert cheyyadaniki split use chestam
x="hello bhai hello kalki   "
print(len(x))#string length check chestam
print(x.strip())
print(len(x))
print(a.capitalize()) #starting letter of a string replaced to capital
print(a.swapcase())#converts upper cace in to lower and lower i nto upper: vice versa
print(a.title())#starting letter of a  each string should be replaced with capital


'''

char=input(("enter numbers separated by commas: "))
num=char.split(",")
num=",".join(num)
print([num],type(num))

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(numbers)



# a,b,c,d=map(int,input("enter a number separated by commas: ").split(","))
# print(a,b,c,d,sep='\n')
# a,b,c,d=list(map(int,input("enter a number separated by commas: ").split(",")))#gives output on a list format
# print([a,b,c,d])

# l1=[1,2,3,4,5]
# l2=l1
# l2[1]=10
# print(l1,l2)