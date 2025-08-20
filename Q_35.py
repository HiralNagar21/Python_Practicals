s=input("Enter a String: ")

frequency={}

for char in s:
    if char in frequency:
        frequency[char] +=1
    else:
        frequency[char] =1


most_frequent_char = max(frequency, key=frequency.get)

print ("String :",s)
print ("Most frequent Character:",most_frequent_char, "with frequency:",frequency[most_frequent_char])