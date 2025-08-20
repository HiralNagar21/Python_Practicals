str = input ("Enter a string: ")

vowels = "aeiouAEIOUY"
count = 0

for char in str:

    if char in vowels:
        count +=1

print ("Totel Vowels:", count)