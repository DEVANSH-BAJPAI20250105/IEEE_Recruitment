import numpy as np
matrix_5 = np.random.randint(0,100, size= (5,5))
matrix_3 = matrix_5[1:4 , 1:4]
row_1 = matrix_3[0, : ]
column_last = matrix_3[ : , 2]
a=0
for i in range (3):
  a=a+(row_1[i] * column_last[i])
print(str(a))
print(matrix_5)
print(matrix_3)

print(row_1)
print(column_last)