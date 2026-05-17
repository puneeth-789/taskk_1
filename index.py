# Python File Handling & Automation Project

import os
import shutil

# Function to create and write data into a text file
def write_file():
    try:
        # Opening file in write mode
        with open("sample.txt", "w") as file:
            file.write("Hello Puneeth!\n")
            file.write("This is Python File Handling Project.\n")
        
        print("File created and data written successfully.")

    except Exception as e:
        print("Error while writing file:", e)


# Function to read data from file
def read_file():
    try:
        # Opening file in read mode
        with open("sample.txt", "r") as file:
            content = file.read()

        print("\nReading File Content:")
        print(content)

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error while reading file:", e)


# Function to rename file
def rename_file():
    try:
        os.rename("sample.txt", "renamed_sample.txt")
        print("File renamed successfully.")

    except FileNotFoundError:
        print("File not found for renaming.")

    except Exception as e:
        print("Error while renaming file:", e)


# Function to move file
def move_file():
    try:
        # Create folder if not exists
        folder_name = "Moved_Files"

        if not os.path.exists(folder_name):
            os.mkdir(folder_name)

        # Move file to folder
        shutil.move("renamed_sample.txt", f"{folder_name}/renamed_sample.txt")

        print("File moved successfully.")

    except FileNotFoundError:
        print("File not found for moving.")

    except Exception as e:
        print("Error while moving file:", e)


# Function to delete file
def delete_file():
    try:
        file_path = "Moved_Files/renamed_sample.txt"

        # Delete file
        os.remove(file_path)

        print("File deleted successfully.")

    except FileNotFoundError:
        print("File not found for deletion.")

    except Exception as e:
        print("Error while deleting file:", e)


# Main Program
print("----- Python File Handling & Automation -----")

write_file()
read_file()
rename_file()
move_file()
delete_file()

print("\nProject Completed Successfully.")