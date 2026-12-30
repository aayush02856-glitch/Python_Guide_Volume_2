#  In a single comprehension, flatten a list of lists and keep only the even numbers.

# Suppose the data is : 
matrix = [                # list of lists
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

flatten_list = [value for row in matrix for value in row if value % 2 == 0]
print(flatten_list)

# Simple !