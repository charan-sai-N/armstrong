dict1={'charan':533,'sai':462,'kalki':1,'power':91}
print(dict1)
print(dict1.get('sai')) #key tho value ni access chestam
print(dict1.get('power',"invalid key"))#value lekapothe error ivvadhu output loo none ani vastadhi or none place loo alternate word(invalid key) ayena ivvachu aadhe advantade deniki
print(dict1.keys())
print(dict1.values())
print(dict1.items())

dict1.update({'power': 99})#update previous values based on key ,if key value is not present it creates new key and value pair
print(dict1)
dict1.update([('first',1),('second',2),('third',3)]) #we can add data in list with a tuple format,if key already exist it changes the value

print(dict1.pop('second'))#it deletes the key value and return the value of a key
print(dict1.popitem())#it deletes last key and value
print(dict1.pop('fire',"invalid key"))#edge case #it returns invalid key if key is not found
print(dict1)
keys=[1,2,3,4,5,6,'seven',8,9]
values=[11,22,33,44,55,66,77,88,99]
print(zip(keys,values))#combines values of keys and values
print(dict(zip(keys,values)))#prints output in dict format