import numpy as np

matrix = np.random.randint(0 , 101 , size=(5,5))
print (matrix)
sum=0
min = max = matrix[0,0]

for i in range(5):
  for j in range (5):
    sum = matrix[i,j] + sum
    if min > matrix[i,j]:
      min= matrix[i,j]
    if max< matrix[i,j]:
      max = matrix [i,j]

mean = sum/25
print (str(mean) + " is the mean value")
print(str(min) + " is the minimum value")
print(str(max) + " is the maximum value")

normalized_matrix = (matrix - min)/(max - min)
np.set_printoptions(precision=3)
print(normalized_matrix)
array=np.array([])

for i in range(5):
  for j in range(5):
    array = np.append(array, normalized_matrix[i,j])

array = np.sort(array)
np.set_printoptions(precision=3)
print(array)