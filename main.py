# Python writing files (.txt, .json, .csv)
import json
import csv


txt_data = "I like Pizza"

employees = ["Eugene", "Squidward", "Spongebob", "Patrick"]

employee_data = {
    "name": "Spongebob",
    "age": 30,
    "job": "Cook"
}

employee_lists = [["Name", "Age", "Job"],
                  ["Spongebob", 30, "Cook"],
                  ["Patrick", 37, "Unemployed"],
                  ["Sandy", 27, "Scientist"]]

# relative file path: when generated, it is in the same project folder as main python file
# use file path of your desktop to output the file onto your desktop
file_path = "output.txt"

# with: a statement used to wrap a block of code to execute
# open function will return a file object
# second parameter is the mode: (w)rite, x will write if file doesn't exist, (a)ppend, (r)ead

# Working with txt files

try:
    with open(file=file_path, mode="w") as file:
        file.write(txt_data)
        print(f"txt file '{file_path}' was created")
except FileExistsError:
    print(f"The file: '{file_path}' already exists")



# Working with lists
'''
try:
    with open(file=file_path, mode="w") as file:
        for employee in employees:
            file.write(employee + "\n")
        print(f"txt file '{file_path}' was created")
except FileExistsError:
    print(f"The file: '{file_path}' already exists")
'''

# Working with .json files
'''
try:
    with open(file=file_path, mode="w") as file:
        json.dump(employee_data, file, indent=4)
        print(f"json file '{file_path}' was created")
except FileExistsError:
    print(f"The file: '{file_path}' already exists")
'''

# Working with .csv files
'''
try:
    with open(file=file_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        for row in employee_lists:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print(f"The file: '{file_path}' already exists")
'''