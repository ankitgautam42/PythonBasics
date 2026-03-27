string = "akg421995@gmail.com"
str1 = "is a personal mail ID"
str2 = "Belongs from kanpur"

print(string[::-1])   # reverse string
reverse_string= "".join(reversed(string))
print(reverse_string)

str4 = string[0:9]
print(string + " " + str1)
print(str4 in string)

# split and trim
var = string.split(".")
print(var)
print(var[0])
print(var[1])


sample_string = "            GoodToGO              "
print(sample_string.strip())
print(sample_string.lstrip())
print(sample_string.rstrip())
