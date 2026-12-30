# Given a list of names and a list of marks, use zip() and enumerate() to print a rank list such as 1. Raj - 91, highest marks first.

names = ['Harry','Ron','Hermione','Draco']
marks = [82,67,98,78]

for rank, (name, score) in enumerate(zip(names,marks),start=1):
    print(f"{rank}. {name} - {score}")

# Easy-peasy 👌