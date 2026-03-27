file = open("C:/Users/ankit/Desktop/test.txt")
#print(file.read())

"""
line = file.readline()
while line != "":
    print(line)
    line = file.readline()
    """
lines = file.readlines()
print(lines)    # List

for line in lines:
    print(line)
file.close()

