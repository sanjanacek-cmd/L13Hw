file1 = open("data.txt", "w")
file1.write("this is an example \n")
file1.write("this is also an example")
file1.close()

#reading the whole file using read
file2 = open("data.txt", "r")
content = file2.read()
print("Using read():")
print(content)
file2.close()

#reading one line using readline
file3=open("data.txt", "r")
print("reading the file in parts ")
print(file3.read(12))
file3.close()


#reading all lines using readlines
file4 = open("data.txt", "r")
lines = file4.readlines()
print("Using readlines():")
print(lines)
file4.close()



















































