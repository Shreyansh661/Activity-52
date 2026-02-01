import array as arr
array1 = arr.array('i',[1,2,4,53,53,2,1,2,2,5,5,6,3,3,6])
print(f"The number of times 3 has occured is {array1.count(3)} times")
print("The reverse of the array is-")
array1.reverse()
print(array1)