# Read the file and store all the lines in a List
# Reverse the list
# Write the reverse list back to file

with open("C:/Users/ankit/Desktop/test.txt",'r') as reader:
    content = reader.readlines()   # List
    reversed(content)
    with open("C:/Users/ankit/Desktop/test.txt",'w') as writer:
        for line in reversed(content):
            writer.write(line)




