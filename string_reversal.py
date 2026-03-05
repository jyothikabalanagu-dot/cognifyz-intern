import os

# Function to reverse a string
def reverse_string(text):
    return text[::-1]

# Take input from user
user_input = input("Enter a string: ")

# Reverse the string
reversed_output = reverse_string(user_input)

# Create 'output' folder if it does not exist
folder_name = "output"
if not os.path.exists(folder_name):
    os.makedirs(folder_name)

# File path
file_path = os.path.join(folder_name, "result.txt")

# Save reversed string to file
with open(file_path, "w") as file:
    file.write("Original String: " + user_input + "\n")
    file.write("Reversed String: " + reversed_output)

print("Reversed string:", reversed_output)
print("Output saved successfully in", file_path)