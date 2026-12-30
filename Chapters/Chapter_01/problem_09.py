#  Sort a list of words by their last letter, breaking ties alphabetically, without changing the original list.

# Suppose tha data is :
words = ['time','people','water','day','work','place','story','home','idea','family']

sorted_words = sorted( words , key= lambda word : (word[-1], word))

print(sorted_words)

# This is the question of intermediate level !