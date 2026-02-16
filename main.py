outputfile = open("output.txt", "w")

inputfile = open("Codingal.txt", "r")

linesseensofar = set()
print("Eliminating duplicates...")

for line in inputfile:
    if line not in linesseensofar:
        outputfile.write(line)
        linesseensofar.add(line)

inputfile.close()
outputfile.close()
