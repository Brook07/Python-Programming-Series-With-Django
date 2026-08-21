import os

# specitfy the directory which you want to list
directory_path = "D:\Python-Programming-Series\Chapter-1"

# list all the directories in the specified path
contents = os.listdir(directory_path)

#print each file and directory name
for items in contents:
 print(items)