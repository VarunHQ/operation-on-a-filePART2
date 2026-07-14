with open("file.txt", "w") as file:
    file.write("Hi! I am Varun. I am 10 yrs old. I love coding and playing minecraft.")
file.close()

with open("file.txt", "r") as file:
    data = file.readlines()
    print("Words in the file are: ")
    for line in data:
        word = line.split()
        print(word)
file.close()