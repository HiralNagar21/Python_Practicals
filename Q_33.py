import string

s = "Hello , my name is John Deo!! NIce to meet you."
no_punctuation = ""

for char in s:
    if char not in string.punctuation:  
        no_punctuation += char

print("Original String: ", s)
print("String Without Punctuation: ", no_punctuation)
