filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Sorry, the file does not exist.")
except IOError:
    print("Sorry, the file cannot be read.")
else:
    print("File read successfully!")
    # content

modified_content = content.upper()
new_filename = "modified_" + filename

with open(new_filename, "w") as new_file:
    new_file.write(modified_content)

print(f"Modified content written to {new_filename}")
filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Sorry, the file does not exist.")
except IOError:
    print("Sorry, the file cannot be read.")
else:
    print("File read successfully!")
    modified_content = content.upper() 
    
    # Example modification
    new_filename = "modified_" + filename

    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"Modified content written to {new_filename}")



