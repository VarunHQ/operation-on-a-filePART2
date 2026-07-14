#create a new file
new_file = open("my_file.txt", "x")
new_file.close()

#check if the file exists or not
import os
print("Checking if the file exists or not... ")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("The file does not exist.")

#create a new file if it doesn't exist
my_file = open("my_file.txt", "w")
my_file.write("Hi! I am Varun. I am 10 yrs old. I love coding python and playing minecraft and ultrakill.")
my_file.close()

#delte file
os.remove("my_file.txt")

#delte folder
os.rmdir("Operations on a file - part 2")