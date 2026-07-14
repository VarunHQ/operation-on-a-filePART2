#program to eliminate repeated lines from a file

#creating a output file
outputFile = open("UpdatedFile.txt", "w")
#reading the input file
inputFile = open("Repeated.txt", "r")

#holds line already seen
lines_seen_sofar = set()
print("Eliminating duplicate lines... ")
#iterating each line into the repeated file
for line in inputFile:
    #checking if the line is unique
    if line not in lines_seen_sofar:
        #writing the unique line into the output file
        outputFile.write(line)
        #adding the unique line to lines_seen_sofar 
        lines_seen_sofar.add(line)
print(inputFile)
#closing the file
inputFile.close()
outputFile.close()