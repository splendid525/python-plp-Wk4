with open("newfile.pdf", "r") as file:
    content = file.read()
    print(content)

with open("newfile.pdf", "a") as file:
    file.write("\nI added this new line to my pdf document.")
    
with open("newfile.pdf", "r") as file:
    content = file.read()
    print(content)

name = input("Enter the name of the file: ")
try:
    with open(name, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("The file cannot be found.")