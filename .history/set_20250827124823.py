c={1,2,3,4,5,6,7,8,9,10}
d={1,2,3,4,55,66,88,99,1000}
print("add",c.add(111),c)#single data nii add cheyyachu
print("update",c.update({123,456,789}),c)#bulk data nii add cheyyachu
print("pop",c.pop(),c)#random gaa ooka element nii pop chestsm
print("remove",c.remove(10),c)#ichina number nii remove chestam :ookavela number lekapothe error vastadhi
print("diacard",c.discard(123445),c)#similar to remove ookavela aha number lekapothe error throw cheyyadhu
print("operations_below")
print("union",c.union(d))#two sets nii add chestam
print("intersection",c.intersection(d))#two sets loo common data print avvudhi
print("difference",c.difference(d))#both sets loo common vi delete ayyi remaining C loo vunna elements anni print avvuthai
print("is subset",c.issubset(d))#true or false loo vastadhi output,same data vunte true vastadhi lekapothe false vastadhi
print("issuperset",c.issuperset(d))#true or false loo vastadhi output,same data vunte true vastadhi lekapothe false vastadhi



#set operations
c={1,2,3,4,5,6,7,8,9,10}
d={1,2,3,4,55,66,88,99,1000}
print("add",c.add(111),c)
print("update",c.update({123,456,789}),c)
print("pop",c.pop(),c)
print("remove",c.remove(10),c)
print("diacard",c.discard(123445),c)
print("operations_below")
print("union",c.union(d))
print("intersection",c.intersection(d))
print("difference",c.difference(d))
print("is subset",c.issubset(d))
print("issuperset",c.issuperset(d))


# list is a ordered collection ,hetrogenous elements
a=[1,2,3,4,5,6,'charan','kalki',4,6,2]
print(type(a))
a.append(5)
print("append",a)
a.extend([3,3,'power'])
print("extend",a)
print("insert",a.insert(0,'purple'))
print("remove",a.remove(1),a)
print("count",a.count(2))
print("index",a.index(2))
print("index",a[4])
print("slicing",a[0:2:1])

#tuple operations
c=(1,2,3,4,5,6,7,8,9,'kalki')
print(type(c))
d=(1,2,3,4,5,6,7,8,9)
print("concatination",c+d)
print(min(d))
print(max(d))
print(sum(d)) 
print(len(d))
print("membership operators")
print(c is d)
print(c is not d)
print(12 not in c)
print("repetation",c*6)

# list is a ordered collection ,hetrogenous elements
a=[1,2,3,4,5,6,'charan','kalki',4,6,2]
print(type(a))
a.append(5)
print("append",a)#append ni last loo single data nii add cheyyadaniki use chestam
a.extend([3,3,'power'])
print("extend",a)#extend nii last loo bulk data add cheyyadaniki use chestam
print("insert",a.insert(0,'purple'))#ooka particular index loo add cheyyadaniki insert use chestam,syntax-(index number,add cheyyalsina data)
print("remove",a.remove(1),a)#ooka number iste aha number ni remove chestam
print("pop",a.pop(4),a)#ooka index number ichi dani prakaram pop chestam
print("count",a.count(2))#list loo ichina number(2)enni sarlu repeat avvutundhoo ani cheptundhii
print("index",a.index(2))#ichina number ee index loo vundho cheptundhi
print("index",a[4])#four index loo vunna number print avvudhiii
print("slicing",a[0:2:1])


c=(1,2,3,4,5,6,7,8,9,'kalki')
print(type(c))
d=(1,2,3,4,5,6,7,8,9)
print("concatination",c+d)#adding of two tuples
print(min(d))#finding minimum value
print(max(d))#finding maximum value
print(sum(d)) #finding total sum of tuple
print(len(d))#finding length of tulpe
print("membership operators")
print(c is d)#two tuples same vunnaya ani check chestam output true or false loo vastadhi
print(c is not d)#two tuples same vunnaya ani check chestam output true or false loo vastadhi
print(12 not in c)#ichina number aha tuple loo vundha leda ani check chestam output true or false loo vastadhi
print("repetation",c*6)#ichina number tho tuple nii multiply chestam


