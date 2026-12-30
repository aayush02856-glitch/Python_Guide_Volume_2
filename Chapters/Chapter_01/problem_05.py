# Using a set comprehension, find the distinct remainders when the squares of 1 to 20 are divided by 7.

distinct_remainder = {(number)**2 % 7 for number in range(1,21)}
print(distinct_remainder)

# Easy-peasy ! 😁