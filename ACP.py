file = open("introduction.txt", "x")
file.close()

import os
print("Checking if the file exists or not ===")
if os.path.exists("introduction.txt"):
    os.remove("introduction.txt")
else:
    print("The file does not exist.")

file = open("introduction.txt", "w")
file.write("Hi! I am Varun. I am 10 yrs old.\n I love coding!\n I like Python and HTML. I also like playing games like Minecraft and Ultrakill.\n I like throwball\n My friends are Kathir who plays with me everyday and we do fun activities together.\n My nickname is maxrun \n Thank you for reading my introduction!")
file.close()

print("Deleting a sample file ===")
os.remove("sample.txt")

print("Deleting a sample folder ===")
os.rmdir("sample_folder")