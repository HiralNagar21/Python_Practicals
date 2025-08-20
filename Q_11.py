import keyword

keywordName = "while"
if keyword.iskeyword(keywordName):
    print("Given Word is a keyword.")
else:
    print("Given Word is not a keyword.")