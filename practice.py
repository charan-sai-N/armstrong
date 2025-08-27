list1=[1,2,3,'vasu','charan','kalki',22,33,'powererer']
list_new=[]
for i in list1:
    if i==int:
        pass
    elif i==str(i):
        list_new.append(i)
        
print(sorted(list_new))
sorted_2=sorted(list_new, key=len)
print(sorted_2)
