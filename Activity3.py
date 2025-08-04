import array as  ar
array1 = ar.array("i",[3,5,3,8,6,7,9])
print(str(array1))
print("Number of appearances of 3 in this array is: "+str(array1.count(3)))
array1.reverse()
print(str(array1))