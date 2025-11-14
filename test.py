import numpy as np

lst = [10, 20, 30, 40]   # Avoid using 'list' as a variable name

array1 = np.array(lst)

# print(array1)

array11 =  array1.ndim
# print(array11)
array1.shape
type(array1)


array2 = array1.reshape(1, 4)
# print(array2)
 



point = np.linspace(1,10,5)

# print(point)


matrix = np.matrix([[1,2,3],[4,5,6],[7,8,9]])

print(matrix)

matrix2 =matrix.transpose()
print(matrix2)

# matrix3 = matrix.