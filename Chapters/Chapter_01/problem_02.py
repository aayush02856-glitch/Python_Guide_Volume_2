#  From a sentence, build a list of the lengths of only those words that have more than three letters.

sentence = 'Hello Everyone thanks for joining today'
result   = [len(word) for word in sentence.split(' ') if len(word) > 3 ]

print(result)
print(sentence)

# Easy-peasy ! 😁