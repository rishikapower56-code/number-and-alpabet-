# Convert alphabets and numbers into 8-bit binary

value = input("Enter alphabets or numbers: ")

for i in value:
    binary = format(ord(i), '08b')
    print(i, "=", binary)