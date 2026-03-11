import numpy as np

"""python_list = [1, 2, 3, 4, 5]
print(python_list, type(python_list))

numpy_array = np.array([1, 2, 3, 4, 5])
print(numpy_array, type(numpy_array))

zeros = np.zeros(8)
ones = np.ones(8)
print(zeros)
print(ones)

print(np.arange(2, 12, 3))
print(np.linspace(2, 5, 20))

# print(python_list + 10) --- This will throws an error as we need a for loop to add up 10 to each element of the list
print (f"Addition: {numpy_array + 10}")
print (f"Subtraction: {numpy_array - 10}")
print (f"Multiplication: {numpy_array * 2}")
print (f"Square: {numpy_array ** 2}")
print (f"Division: {numpy_array / 2}")

array1 = np.array([10, 20, 30, 40])
array2 = np.array([1, 2, 3, 4])
print(array1 + array2)

# 3D array
array_3D = np.array([[[1, 2],[3, 4]],
                    [[5, 6],[7, 8]]])
print(array_3D)
print(array_3D.shape)

# Change the shape of an array 
# From 1D to 3D
# The new shape and the total elements in old array should be matched 
array_1D = np.arange(2, 60, 6)
print(array_1D)
reshaped_array = array_1D.reshape (5, 2)
print(reshaped_array)
print(reshaped_array.reshape(-1)) # back to 1D


# Slicing and Indexing
array = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
print(array[0] , array[-3])

print (array[3:])
print (array[:3])
print (array[-2:])
print (array[::3])

# Slicing of 2D array
matrix = np.array([[1, 2, 3],
                     [4, 5, 6],
                     [7, 8, 9]])

print(matrix[0])        # Print 1st row
print(matrix[2][1])     # Print 8
print(matrix[1, 2])     # Print 6
print(matrix[:,1])      # Print Column
print(matrix[:2][:2])
print(matrix[:2,:2])

# Boolean Indexing
scores = np.array([85, 92, 78, 95, 88, 73, 90])
high_score = scores > 85
print (high_score)
print (scores[high_score])

mid_range = (scores < 85) & (scores > 70)
print (mid_range)
print (scores[mid_range])

data = np.array([23, 45, 67, 89, 34, 56, 78, 90, 21])
print(f"Sum: {np.sum(data)}")
print(f"Minimum: {np.min(data)}")
print(f"Maximum: {np.max(data)}")
print(f"Mean: {np.mean(data):.2f}")
print(f"Median: {np.median(data)}")
print(f"Standard Deviation: {np.std(data):.2f}")

matrixx = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])
print(matrixx[1])
print(matrixx[:,1])
print(np.sum(matrixx))
print(np.sum(matrixx[0]))  # sum of 1st row
print(np.sum(matrixx[:,2])) # sum of 3rd column
print(np.sum(matrixx, axis = 0)) # sum of each column
print(np.sum(matrixx, axis = 1)) # sum of each row


python_list = [1, 0.2, 'A', ]
print(python_list)

numpy_array = np.array([1, 0.2, 'A', ])
print(numpy_array)
"""

test_array = np.array([[1, 2, 3],
                       [4, 5, 6],
                       [7, 8, 9]])
print(test_array.sum(axis = 0))
print(np.sum(test_array, axis = 0))
print(np.sum(test_array,axis = None)) # sum of all elements
print(test_array * 2 - test_array.mean())


name1 = "greeshma"
name2 = "b" 

print(sum(name1, name2))