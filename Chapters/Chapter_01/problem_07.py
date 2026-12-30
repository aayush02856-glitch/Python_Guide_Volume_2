#  Create a 5 x 5 identity matrix with a nested comprehension.

matrix = [[row * value for value in range(1,6)] for row in range (1,6)]

print(matrix)