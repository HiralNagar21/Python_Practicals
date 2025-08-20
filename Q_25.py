str=input("Enter a string. ")


freguency = {}

for char in str:

    if char in freguency:
        freguency[char] +=1
    else:
        freguency[char]=1


print ("String: ", str)
print ("Frequency of characters: ")

for i, j in freguency.items():
    print (f"{i}:{j}")
