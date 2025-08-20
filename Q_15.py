s= input ("Enter a string: ")

while True:
    print("\nMenu")
    print("1. Length of String")
    print("2. Convert to UpperCase")
    print("3. Convert to LowerCase")
    print("4. Reverse the String")
    print("5. Exit")

    choice=input("Enter Your Choice: ")

    if choice=='1':
        print("Length of String: ",len(s))
    elif choice=='2':
        print("UpperCase: ",s.upper())
    elif choice=='3':
        print("LowerCase: ",s.lower())
    elif choice=='4':
        print("Reversed: ",s[::-1])
    elif choice=='5':
        print("Exit the Program ")
        break
    else:
        print("Invalid Choice")