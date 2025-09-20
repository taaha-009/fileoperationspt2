with open('demo.txt', 'w') as file:
     file.write("I like reading books and watching movies")
file.close()

#file splitting into words

with open('demo.txt', 'r') as file:
     data = file.readlines()
     for line in data:
          word = line.split()
          print(word)
file.close()

#checking if file exists or not

newfile = open('new_file.txt', 'w')
newfile.write("abcdefg")
newfile.close()

import os
print("Check to verify file's existance")
if os.path.exists("new_file.txt"):
     print("File exists")
else:
     print("Doesnt exist")


#creating a new file if it doesnt exist

file = open("file1.txt", 'w')
file.write("Grass is green")
file.close()

os.remove('file2.txt')
os.rmdir('DeleteableFolder') #remove directory (folder name needs to be exact)