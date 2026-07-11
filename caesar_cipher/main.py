print("CAESAR CIPHER")

print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter Choice : ")

message = input("Enter Message : ")
shift = int(input("Enter Shift Value : "))

result = ""

if choice == "1":

    for char in message:

        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            result += char

    print("\nEncrypted Message :", result)

elif choice == "2":

    for char in message:

        if char.isupper():
            result += chr((ord(char) - 65 - shift) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 - shift) % 26 + 97)

        else:
            result += char

    print("\nDecrypted Message :", result)

else:

    print("Invalid Choice")