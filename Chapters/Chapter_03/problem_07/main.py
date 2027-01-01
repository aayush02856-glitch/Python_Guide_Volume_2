# Use dir() and a comprehension to list all names in math that start with the letter s.

import math

s_names = [name for name in dir(math) if name.lower().startswith('s')]
print(s_names)